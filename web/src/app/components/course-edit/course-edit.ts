import { Component, OnInit } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { ActivatedRoute, Router } from '@angular/router';

import { CourseService } from '../../services/course';

@Component({
  selector: 'app-course-edit',
  standalone: true,
  imports: [FormsModule],
  templateUrl: './course-edit.html',
  styleUrl: './course-edit.css'
})
export class CourseEdit implements OnInit {
  courseId = 0;
  loading = true;
  errorMessage = '';
  courseData: any = {
    course_name: '',
    department: '',
    duration: '',
    fees: '',
    seats: '',
    eligibility: '',
    description: ''
  };

  constructor(
    private route: ActivatedRoute,
    private router: Router,
    private courseService: CourseService
  ) {}

  ngOnInit(): void {
    this.courseId = Number(this.route.snapshot.paramMap.get('id'));
    if (!this.courseId) {
      this.errorMessage = 'Invalid course id';
      this.loading = false;
      return;
    }

    this.courseService.getCourseById(this.courseId).subscribe({
      next: (response: any) => {
        this.courseData = response;
        this.loading = false;
      },
      error: (error) => {
        this.errorMessage = error.error?.message || 'Course not found';
        this.loading = false;
      }
    });
  }

  updateCourse() {
    this.courseService.updateCourse(this.courseId, this.courseData).subscribe({
      next: (response: any) => {
        alert(response.message);
        this.router.navigateByUrl('/courses');
      },
      error: (error) => {
        alert(error.error?.message || 'Failed to update course');
      }
    });
  }
}
