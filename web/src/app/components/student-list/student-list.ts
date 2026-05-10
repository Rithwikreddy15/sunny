import { Component, OnInit } from '@angular/core';

import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { RouterLink } from '@angular/router';

import { StudentService } from '../../services/student';

@Component({
  selector: 'app-student-list',

  standalone: true,

  imports: [CommonModule, FormsModule, RouterLink],

  templateUrl: './student-list.html',

  styleUrl: './student-list.css'
})

export class StudentList implements OnInit {

  students: any[] = [];
  loading = false;
  errorMessage = '';
  searchQuery = '';
  selectedStudent: any = null;
  isEditing = false;

  pageSize = 5;
  currentPage = 1;
  paginatedStudents: any[] = [];
  totalPages = 1;

  constructor(private studentService: StudentService) {}

  ngOnInit(): void {

    this.loadStudents();

  }

  loadStudents() {
    this.loading = true;
    this.errorMessage = '';

    this.studentService
      .getStudents()
      .subscribe({

        next: (response: any) => {

          this.students = Array.isArray(response) ? response : [];
          this.currentPage = 1;
          this.applyPagination();
          this.loading = false;

        },

        error: (error) => {

          console.log(error);
          this.students = [];
          this.paginatedStudents = [];
          this.totalPages = 1;
          this.loading = false;
          this.errorMessage = 'Failed to load students. Check backend server.';

        }

      });

  }

  searchStudents() {
    this.loading = true;
    this.errorMessage = '';

    const query = this.searchQuery.trim();

    const request$ = query
      ? this.studentService.searchStudents(query)
      : this.studentService.getStudents();

    request$.subscribe({

      next: (response: any) => {
        this.students = Array.isArray(response) ? response : [];
        this.currentPage = 1;
        this.applyPagination();
        this.loading = false;
      },

      error: (error) => {
        console.log(error);
        this.students = [];
        this.paginatedStudents = [];
        this.totalPages = 1;
        this.loading = false;
        this.errorMessage = 'Search failed. Try again.';
      }

    });

  }

  applyPagination() {
    this.totalPages = Math.max(1, Math.ceil(this.students.length / this.pageSize));
    if (this.currentPage > this.totalPages) {
      this.currentPage = this.totalPages;
    }

    const startIndex = (this.currentPage - 1) * this.pageSize;
    const endIndex = startIndex + this.pageSize;
    this.paginatedStudents = this.students.slice(startIndex, endIndex);
  }

  onPageSizeChange() {
    this.currentPage = 1;
    this.applyPagination();
  }

  nextPage() {
    if (this.currentPage < this.totalPages) {
      this.currentPage += 1;
      this.applyPagination();
    }
  }

  previousPage() {
    if (this.currentPage > 1) {
      this.currentPage -= 1;
      this.applyPagination();
    }
  }

  openEditForm(student: any) {
    this.selectedStudent = { ...student };
    this.isEditing = true;
  }

  cancelEdit() {
    this.isEditing = false;
    this.selectedStudent = null;
  }

  updateStudent() {
    if (!this.selectedStudent?.id) {
      return;
    }

    this.studentService
      .updateStudent(this.selectedStudent.id, this.selectedStudent)
      .subscribe({
        next: (response: any) => {
          alert(response.message);
          this.cancelEdit();
          this.searchStudents();
        },
        error: (error) => {
          console.log(error);
          if (error.error?.message) {
            alert(error.error.message);
          } else {
            alert('Failed to update student');
          }
        }
      });
  }

  deleteStudent(studentId: number) {

    if (confirm('Are you sure to delete?')) {

      this.studentService
        .deleteStudent(studentId)
        .subscribe({

          next: (response: any) => {

            alert(response.message);

          this.loadStudents();

          },

          error: (error) => {

            console.log(error);

          }

        });

    }

  }

}
