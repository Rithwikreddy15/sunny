import { Component, OnInit } from '@angular/core';
import { RouterLink } from '@angular/router';
import { CommonModule } from '@angular/common';
import { StudentService } from '../../services/student';
import { AdmissionApplicationService } from '../../services/admission-application';
import { CourseDropService } from '../../services/course-drop';

@Component({
  selector: 'app-student-dashboard',
  standalone: true,
  imports: [RouterLink, CommonModule],
  templateUrl: './student-dashboard.html',
  styleUrl: './student-dashboard.css'
})
export class StudentDashboard implements OnInit {
  student: any = null;
  registrations: any[] = [];
  dropRequestMessage = '';
  paymentNotice = '';

  step1Completed = false;
  step2Completed = false;
  step3Completed = false;

  constructor(
    private studentService: StudentService,
    private applicationService: AdmissionApplicationService,
    private dropService: CourseDropService
  ) { }

  ngOnInit() {
    if (typeof window !== 'undefined') {
      const raw = window.localStorage.getItem('cams_user');
      if (raw) {
        const user = JSON.parse(raw);
        if (user.role === 'student') {
          this.fetchStudentData(user.id);
        }
      }
    }
  }

  fetchStudentData(id: number) {
    this.studentService.getStudentById(id).subscribe({
      next: (student: any) => {
        this.student = student;
        // Check Step 1: Personal Details (Always created first, but verify if they have education details)
        if (student && student.percentage_10th > 0 && student.percentage_12th > 0) {
          this.step1Completed = true;
        }

        // Check Step 2: Documents
        if (student && student.document_submission_status === 'Submitted') {
          this.step2Completed = true;
        }
      }
    });

    this.applicationService.getApplications(id).subscribe({
      next: (res: any) => {
        if (Array.isArray(res) && res.length > 0) {
          this.registrations = res;
          this.step3Completed = true;
          this.updatePaymentNotice();
        }
      }
    });

    this.loadDropRequestStatus(id);
  }

  loadDropRequestStatus(studentId: number) {
    this.dropService.getDropRequests(studentId).subscribe({
      next: (res: any) => {
        if (!Array.isArray(res) || res.length === 0) {
          this.dropRequestMessage = '';
          return;
        }

        const pending = res.find((req: any) => req.status === 'Pending');
        const approved = res.find((req: any) => req.status === 'Approved');
        const rejected = res.find((req: any) => req.status === 'Rejected');

        if (pending) {
          this.dropRequestMessage = 'Course Drop Request Pending Review';
        } else if (approved) {
          this.dropRequestMessage = 'Successfully Dropped From Course';
        } else if (rejected) {
          this.dropRequestMessage = 'Drop Request Rejected';
        } else {
          this.dropRequestMessage = '';
        }
      },
      error: () => {
        this.dropRequestMessage = '';
      }
    });
  }

  get progressPercentage(): number {
    let completed = 0;
    if (this.step1Completed) completed += 33;
    if (this.step2Completed) completed += 33;
    if (this.step3Completed) completed += 34;
    return completed;
  }

  updatePaymentNotice(): void {
    if (!Array.isArray(this.registrations)) {
      this.paymentNotice = '';
      return;
    }

    const pendingPayment = this.registrations.find((reg: any) => reg.registration_status === 'Approved - Payment Pending');
    const submittedPayment = this.registrations.find((reg: any) => reg.registration_status === 'Payment Submitted');
    const fullyApproved = this.registrations.find((reg: any) => reg.registration_status === 'Fully Approved');

    if (pendingPayment) {
      this.paymentNotice = 'Please complete course payment. Visit the Payments section to upload proof.';
    } else if (submittedPayment) {
      this.paymentNotice = 'Payment submitted successfully. Verification is pending.';
    } else if (fullyApproved) {
      this.paymentNotice = 'Registration fully approved. You can download your offer letter from applications.';
    } else {
      this.paymentNotice = '';
    }
  }
}
