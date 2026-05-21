import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { AdmissionApplicationService } from '../../services/admission-application';
import { CourseDropService } from '../../services/course-drop';

@Component({
  selector: 'app-student-drop-course',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './student-drop-course.html',
  styleUrl: './student-drop-course.css'
})
export class StudentDropCourse implements OnInit {
  approvedRegistrations: any[] = [];
  dropRequests: any[] = [];
  selectedRegistration: any = null;
  reason = '';
  loading = false;
  submitting = false;
  errorMessage = '';
  successMessage = '';

  constructor(
    private applicationService: AdmissionApplicationService,
    private dropService: CourseDropService
  ) {}

  ngOnInit() {
    this.loadApprovedRegistrations();
    this.loadDropRequests();
  }

  get studentId(): number | null {
    if (typeof window === 'undefined') return null;
    const raw = window.localStorage.getItem('cams_user');
    if (!raw) return null;
    const user = JSON.parse(raw);
    return user.role === 'student' ? user.id : null;
  }

  get dropRequestMap() {
    const map: Record<number, any> = {};
    for (const item of this.dropRequests) {
      map[item.course_registration_id] = item;
    }
    return map;
  }

  loadApprovedRegistrations() {
    const studentId = this.studentId;
    if (!studentId) {
      this.errorMessage = 'Student session not found.';
      return;
    }

    this.loading = true;
    this.applicationService.getApplications(studentId).subscribe({
      next: (res: any) => {
        const allRegs = Array.isArray(res) ? res : [];
        this.approvedRegistrations = allRegs.filter((reg: any) =>
          ['Approved - Payment Pending', 'Payment Submitted', 'Payment Verified', 'Fully Approved']
            .includes(reg.registration_status)
        );
        this.loading = false;
      },
      error: () => {
        this.errorMessage = 'Failed to load approved registrations.';
        this.loading = false;
      }
    });
  }

  loadDropRequests() {
    const studentId = this.studentId;
    if (!studentId) {
      return;
    }

    this.dropService.getDropRequests(studentId).subscribe({
      next: (res: any) => {
        this.dropRequests = Array.isArray(res) ? res : [];
      },
      error: () => {
        this.dropRequests = [];
      }
    });
  }

  selectRegistration(registration: any) {
    this.selectedRegistration = registration;
    this.reason = '';
    this.successMessage = '';
    this.errorMessage = '';
  }

  hasPendingDropRequest(registration: any): boolean {
    const request = this.dropRequestMap[registration.id];
    return request?.status === 'Pending';
  }

  submitDropRequest() {
    if (!this.selectedRegistration) {
      this.errorMessage = 'Please select a course registration first.';
      return;
    }

    if (!this.reason || this.reason.trim().length < 10) {
      this.errorMessage = 'Drop reason must be at least 10 characters.';
      return;
    }

    const studentId = this.studentId;
    if (!studentId) {
      this.errorMessage = 'Student session not found.';
      return;
    }

    if (this.hasPendingDropRequest(this.selectedRegistration)) {
      this.errorMessage = 'A pending drop request already exists for this registration.';
      return;
    }

    this.submitting = true;
    this.errorMessage = '';
    this.successMessage = '';

    this.dropService.createDropRequest({
      student_id: studentId,
      course_registration_id: this.selectedRegistration.id,
      reason: this.reason.trim()
    }).subscribe({
      next: (res: any) => {
        this.successMessage = res.message || 'Course drop request submitted successfully.';
        this.selectedRegistration = null;
        this.reason = '';
        this.submitting = false;
        this.loadDropRequests();
      },
      error: (err) => {
        this.errorMessage = err.error?.message || 'Failed to submit drop request';
        this.submitting = false;
      }
    });
  }
}
