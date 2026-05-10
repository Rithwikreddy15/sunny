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

  loadApplications() {
    this.loading = true;
    this.errorMessage = '';

    this.applicationService.getApplications().subscribe({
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
}
