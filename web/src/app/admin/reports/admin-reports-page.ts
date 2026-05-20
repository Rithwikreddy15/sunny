import { Component } from '@angular/core';

@Component({
  selector: 'app-admin-reports-page',
  standalone: true,
  template: `
    <div class="container mt-4">
      <div class="card shadow-sm border-0 p-4">
        <h4 class="fw-bold mb-4"><i class="bi bi-file-earmark-bar-graph text-primary me-2"></i>Reports & Export Center</h4>
        <p class="text-muted mb-4">Export platform data directly to CSV/Excel formats for external reporting and analytics.</p>
        
        <div class="row g-4">
          <div class="col-md-6">
            <div class="border rounded p-4 h-100 bg-light">
              <h5 class="fw-bold"><i class="bi bi-people text-info me-2"></i>Student Profiles Report</h5>
              <p class="small text-muted">Includes all registered students, their demographic information, and document submission statuses.</p>
              <button class="btn btn-outline-primary" (click)="downloadStudentsCSV()"><i class="bi bi-download me-2"></i>Download Students CSV</button>
            </div>
          </div>
          
          <div class="col-md-6">
            <div class="border rounded p-4 h-100 bg-light">
              <h5 class="fw-bold"><i class="bi bi-journal-text text-success me-2"></i>Course Registrations Report</h5>
              <p class="small text-muted">Includes all pending, approved, and rejected course registrations across the platform.</p>
              <button class="btn btn-outline-success" (click)="downloadRegistrationsCSV()"><i class="bi bi-download me-2"></i>Download Registrations CSV</button>
            </div>
          </div>
        </div>
      </div>
    </div>
  `
})
export class AdminReportsPage {
  
  downloadStudentsCSV() {
    window.open('http://127.0.0.1:5000/reports/students/csv', '_blank');
  }

  downloadRegistrationsCSV() {
    window.open('http://127.0.0.1:5000/reports/registrations/csv', '_blank');
  }
}
