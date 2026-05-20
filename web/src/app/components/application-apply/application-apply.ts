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

  existingRegistrations: any[] = [];
  showForm: boolean = true;

  constructor(
    private studentService: StudentService,
    private courseService: CourseService,
    private applicationService: AdmissionApplicationService
  ) { }

  ngOnInit(): void {
    if (typeof window !== 'undefined') {
      const raw = window.localStorage.getItem('cams_user');
      if (raw) {
        const user = JSON.parse(raw);
        if (user.role === 'student') {
          this.formData.student_id = user.id;
          this.checkExistingRegistrations(user.id);
        }
      }
    }

    // Only load students if Admin is viewing (optional feature, but better to hide dropdown in UI for students)
    this.studentService.getStudents().subscribe({
      next: (res: any) => this.students = Array.isArray(res) ? res : []
    });

    this.courseService.getCourses().subscribe({
      next: (res: any) => this.courses = Array.isArray(res) ? res : []
    });
  }

  checkExistingRegistrations(studentId: string | number) {
    this.applicationService.getApplications(Number(studentId)).subscribe({
      next: (res: any) => {
        if (Array.isArray(res) && res.length > 0) {
          this.existingRegistrations = res;
          this.showForm = false;
        }
      }
    });
  }

  applyCourse() {
    this.applicationService.createApplication(this.formData).subscribe({
      next: (response: any) => {
        alert("Course Registration Submitted Successfully!");
        this.formData.course_id = '';
        this.checkExistingRegistrations(this.formData.student_id);
      },
      error: (error) => {
        alert(error.error?.message || 'Failed to submit registration');
      }
    });
  }

  selectCourseAndApply(courseId: string | number) {
    if (!this.formData.student_id) {
      alert("Error: Student profile not found in session. Please login again.");
      return;
    }
    this.formData.course_id = courseId;
    this.applyCourse();
  }
}
