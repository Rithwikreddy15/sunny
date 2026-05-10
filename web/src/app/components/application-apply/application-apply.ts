import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';

import { StudentService } from '../../services/student';
import { CourseService } from '../../services/course';
import { AdmissionApplicationService } from '../../services/admission-application';

@Component({
  selector: 'app-application-apply',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './application-apply.html',
  styleUrl: './application-apply.css'
})
export class ApplicationApply implements OnInit {
  students: any[] = [];
  courses: any[] = [];

  formData: any = {
    student_id: '',
    course_id: '',
    remarks: ''
  };

  constructor(
    private studentService: StudentService,
    private courseService: CourseService,
    private applicationService: AdmissionApplicationService
  ) {}

  ngOnInit(): void {
    this.studentService.getStudents().subscribe({
      next: (res: any) => this.students = Array.isArray(res) ? res : []
    });

    this.courseService.getCourses().subscribe({
      next: (res: any) => this.courses = Array.isArray(res) ? res : []
    });
  }

  applyCourse() {
    this.applicationService.createApplication(this.formData).subscribe({
      next: (response: any) => {
        alert(response.message);
        this.formData = {
          student_id: '',
          course_id: '',
          remarks: ''
        };
      },
      error: (error) => {
        alert(error.error?.message || 'Failed to submit application');
      }
    });
  }
}
