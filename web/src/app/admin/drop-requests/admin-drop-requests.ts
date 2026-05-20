import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { CourseDropService } from '../../services/course-drop';

@Component({
  selector: 'app-admin-drop-requests',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './admin-drop-requests.html',
  styleUrl: './admin-drop-requests.css'
})
export class AdminDropRequests implements OnInit {
  requests: any[] = [];
  loading = false;
  message = '';
  error = '';

  constructor(private dropService: CourseDropService) {}

  ngOnInit() {
    this.loadDropRequests();
  }

  loadDropRequests() {
    this.loading = true;
    this.error = '';

    this.dropService.getDropRequests().subscribe({
      next: (res: any) => {
        this.requests = Array.isArray(res) ? res.map((request: any) => ({
          ...request,
          adminRemarks: request.admin_remarks || ''
        })) : [];
        this.loading = false;
      },
      error: () => {
        this.error = 'Failed to load course drop requests.';
        this.loading = false;
      }
    });
  }

  reviewRequest(request: any, status: string) {
    if (!request.adminRemarks || request.adminRemarks.trim().length < 5) {
      this.error = 'Admin remarks must be at least 5 characters.';
      return;
    }

    this.loading = true;
    this.error = '';
    this.message = '';

    this.dropService.reviewDropRequest(request.id, {
      status,
      admin_remarks: request.adminRemarks.trim()
    }).subscribe({
      next: (res: any) => {
        this.message = res.message || `Drop request ${status.toLowerCase()} successfully.`;
        this.loading = false;
        this.loadDropRequests();
      },
      error: (err) => {
        this.error = err.error?.message || 'Unable to update drop request status.';
        this.loading = false;
      }
    });
  }
}
