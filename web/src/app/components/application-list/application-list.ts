import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';

import { AdmissionApplicationService } from '../../services/admission-application';

@Component({
  selector: 'app-application-list',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './application-list.html',
  styleUrl: './application-list.css'
})
export class ApplicationList implements OnInit {
  applications: any[] = [];
  loading = false;
  errorMessage = '';

  constructor(private applicationService: AdmissionApplicationService) {}

  ngOnInit(): void {
    this.loadApplications();
  }

  get role(): string {
    if (typeof window === 'undefined') return 'student';
    const raw = window.localStorage.getItem('cams_user');
    if (!raw) return 'student';
    return JSON.parse(raw).role || 'student';
  }

  private getStudentId(): number | null {
    if (typeof window === 'undefined') return null;
    const raw = window.localStorage.getItem('cams_user');
    if (!raw) return null;
    const user = JSON.parse(raw);
    return user.role === 'student' ? user.id : null;
  }

  loadApplications() {
    this.loading = true;
    this.errorMessage = '';

    const studentId = this.role === 'student' ? this.getStudentId() : undefined;
    this.applicationService.getApplications(studentId ?? undefined).subscribe({
      next: (response: any) => {
        this.applications = Array.isArray(response) ? response : [];
        this.loading = false;
      },
      error: () => {
        this.errorMessage = 'Failed to load applications';
        this.loading = false;
      }
    });
  }

  updateStatus(application: any, status: string) {
    const payload = {
      application_status: status,
      payment_status: application.payment_status || 'Pending',
      remarks: application.remarks || ''
    };

    this.applicationService.updateApplication(application.id, payload).subscribe({
      next: (response: any) => {
        alert(response.message);
        this.loadApplications();
      },
      error: (error) => {
        alert(error.error?.message || 'Failed to update status');
      }
    });
  }

  downloadPdf(registrationId: number) {
    this.applicationService.downloadRegistrationPdf(registrationId).subscribe({
      next: (blob: Blob) => {
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `Registration_${registrationId}.pdf`;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        window.URL.revokeObjectURL(url);
      },
      error: () => {
        alert('Failed to download PDF');
      }
    });
  }
}
