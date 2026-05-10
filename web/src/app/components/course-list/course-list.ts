import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterLink } from '@angular/router';

import { CourseService } from '../../services/course';

@Component({
  selector: 'app-course-list',
  standalone: true,
  imports: [CommonModule, RouterLink],
  templateUrl: './course-list.html',
  styleUrl: './course-list.css'
})
export class CourseList implements OnInit {
  courses: any[] = [];
  loading = false;
  errorMessage = '';

  constructor(private courseService: CourseService) {}

  ngOnInit(): void {
    this.loadCourses();
  }

  loadCourses() {
    this.loading = true;
    this.errorMessage = '';

    this.courseService.getCourses().subscribe({
      next: (response: any) => {
        this.courses = Array.isArray(response) ? response : [];
        this.loading = false;
      },
      error: () => {
        this.loading = false;
        this.errorMessage = 'Failed to load courses';
      }
    });
  }

  deleteCourse(courseId: number) {
    if (!confirm('Are you sure to delete this course?')) {
      return;
    }

    this.courseService.deleteCourse(courseId).subscribe({
      next: (response: any) => {
        alert(response.message);
        this.loadCourses();
      },
      error: (error) => {
        alert(error.error?.message || 'Failed to delete course');
      }
    });
  }
}
