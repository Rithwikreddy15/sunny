import { Component } from '@angular/core';
import { FormsModule } from '@angular/forms';

import { CourseService } from '../../services/course';

@Component({
  selector: 'app-course-register',
  standalone: true,
  imports: [FormsModule],
  templateUrl: './course-register.html',
  styleUrl: './course-register.css'
})
export class CourseRegister {

  courseData: any = {
    course_name: '',
    department: '',
    duration: '',
    fees: '',
    seats: '',
    eligibility: '',
    description: ''
  };

  constructor(private courseService: CourseService) {}

  createCourse() {
    this.courseService.createCourse(this.courseData).subscribe({
      next: (response: any) => {
        alert(response.message);
        this.courseData = {
          course_name: '',
          department: '',
          duration: '',
          fees: '',
          seats: '',
          eligibility: '',
          description: ''
        };
      },
      error: (error) => {
        if (error.error?.message) {
          alert(error.error.message);
        } else {
          alert('Failed to create course');
        }
      }
    });
  }
}
