import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ActivatedRoute, RouterLink } from '@angular/router';
import { FormsModule } from '@angular/forms';
import { ChangeDetectorRef } from '@angular/core';

import { StudentService } from '../../services/student';
import { DocumentService } from '../../services/document';
import { AdmissionApplicationService } from '../../services/admission-application';

@Component({
  selector: 'app-student-details',
  standalone: true,
  imports: [CommonModule, RouterLink, FormsModule],
  templateUrl: './student-details.html',
  styleUrl: './student-details.css'
})
export class StudentDetails implements OnInit {

  student: any = null;
  documents: any[] = [];
  registrations: any[] = [];
  loading = true;
  errorMessage = '';

  constructor(
    private route: ActivatedRoute,
    private studentService: StudentService,
    private documentService: DocumentService,
    private applicationService: AdmissionApplicationService,
    private cdr: ChangeDetectorRef
  ) { }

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
        if (!this.student) {
          this.errorMessage = 'Student details not available.';
          this.loading = false;
          this.cdr.detectChanges();
        } else {
          this.fetchDocuments(studentId);
          this.fetchRegistrations(studentId);
        }
      },
      error: (error) => {
        this.loading = false;
        this.errorMessage = error?.error?.message || 'Student not found';
        this.cdr.detectChanges();
      }
    });
  }

  fetchDocuments(studentId: number): void {
    this.documentService.getStudentDocuments(studentId).subscribe({
      next: (res: any) => {
        this.documents = Array.isArray(res) ? res : [];
      }
    });
  }

  fetchRegistrations(studentId: number): void {
    this.applicationService.getApplications(studentId).subscribe({
      next: (res: any) => {
        this.registrations = Array.isArray(res) ? res : [];
        this.loading = false;
        this.cdr.detectChanges();
      },
      error: () => {
        this.loading = false;
        this.cdr.detectChanges();
      }
    });
  }

  updateRegistrationStatus(registration: any, status: string) {
    const payload = {
      registration_status: status,
      remarks: registration.remarks || ''
    };

    this.applicationService.updateApplication(registration.id, payload).subscribe({
      next: (response: any) => {
        registration.registration_status = status;
        registration.remarks = payload.remarks;
        this.cdr.detectChanges();
      },
      error: (error) => {
        alert(error.error?.message || 'Failed to update status');
      }
    });
  }

  getStatusDisplayText(status: string): string {
    switch (status) {
      case 'Pending Review':
        return 'PENDING REVIEW';
      case 'Approved - Payment Pending':
        return 'APPROVED - AWAITING PAYMENT';
      case 'Payment Submitted':
        return 'PAYMENT SUBMITTED FOR VERIFICATION';
      case 'Payment Verified':
        return 'PAYMENT VERIFIED';
      case 'Fully Approved':
        return 'FULLY APPROVED - OFFER LETTER READY';
      case 'Rejected':
        return 'REJECTED';
      case 'Dropped':
        return 'DROPPED';
      default:
        return status;
    }
  }

}
