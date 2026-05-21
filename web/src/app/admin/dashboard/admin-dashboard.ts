import { AfterViewInit, Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { DashboardService } from '../../services/dashboard';
import Chart from 'chart.js/auto';

@Component({
  selector: 'app-admin-dashboard',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './admin-dashboard.html',
  styleUrl: './admin-dashboard.css'
})
export class AdminDashboard implements AfterViewInit {
  summary: any = null;

  constructor(private dashboardService: DashboardService) {}

  ngAfterViewInit(): void {
    this.dashboardService.getSummary().subscribe({
      next: (res: any) => {
        this.summary = res;
        if (typeof document !== 'undefined') {
          this.renderChart(res);
        }
      }
    });
  }

  renderChart(res: any): void {
    const canvas = document.getElementById('admissionChart') as HTMLCanvasElement | null;
    if (!canvas) {
      return;
    }

    new Chart(canvas, {
      type: 'bar',
      data: {
        labels: ['Students', 'Courses', 'Registrations', 'Pending Review', 'Payment Pending/Verified', 'Rejected'],
        datasets: [{
          label: 'Platform Metrics',
          data: [
            res.total_students || 0,
            res.total_courses || 0,
            res.total_applications || 0,
            res.pending_registrations || 0,
            res.approved_applications || 0,
            res.rejected_registrations || 0
          ]
        }]
      },
      options: { responsive: true }
    });
  }
}
