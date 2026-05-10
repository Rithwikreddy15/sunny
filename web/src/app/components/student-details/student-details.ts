import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ActivatedRoute, RouterLink } from '@angular/router';

import { StudentService } from '../../services/student';

@Component({
  selector: 'app-student-details',
  standalone: true,
  imports: [CommonModule, RouterLink],
  templateUrl: './student-details.html',
  styleUrl: './student-details.css'
})
export class StudentDetails implements OnInit {

  student: any = null;
  loading = true;
  errorMessage = '';

  constructor(
    private route: ActivatedRoute,
    private studentService: StudentService
  ) {}

  ngOnInit(): void {
    this.route.paramMap.subscribe((params) => {
      const studentId = Number(params.get('id'));

      if (!studentId) {
        this.errorMessage = 'Invalid student id';
        this.loading = false;
        return;
      }

      this.fetchStudentDetails(studentId);
    });
  }

  fetchStudentDetails(studentId: number): void {
    this.loading = true;
    this.errorMessage = '';
    this.student = null;

    this.studentService.getStudentById(studentId).subscribe({
      next: (response: any) => {
        this.student = response && response.id ? response : null;
        this.loading = false;

        if (!this.student) {
          this.errorMessage = 'Student details not available.';
        }
      },
      error: (error) => {
        this.loading = false;
        this.errorMessage = error?.error?.message || 'Student not found';
      }
    });
  }

}
