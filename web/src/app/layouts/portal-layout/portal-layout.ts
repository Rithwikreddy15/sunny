import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { Router, RouterLink, RouterOutlet } from '@angular/router';
import { HttpClient } from '@angular/common/http';

@Component({
  selector: 'app-portal-layout',
  standalone: true,
  imports: [CommonModule, RouterOutlet, RouterLink],
  templateUrl: './portal-layout.html',
  styleUrl: './portal-layout.css'
})
export class PortalLayout implements OnInit {
  sidebarCollapsed = false;
  showDropCourseMenu = false;

  constructor(private router: Router, private http: HttpClient) {}

  ngOnInit() {
    const raw = typeof window !== 'undefined' ? window.localStorage.getItem('cams_user') : null;
    if (raw) {
      const user = JSON.parse(raw);
      if (user.role === 'student' && user.id) {
        this.checkApprovedRegistrations(user.id);
      }
    }
  }

  private checkApprovedRegistrations(studentId: number) {
    const url = `http://127.0.0.1:5000/registrations?student_id=${studentId}`;
    this.http.get<any[]>(url).subscribe({
      next: (data) => {
        this.showDropCourseMenu = Array.isArray(data) && data.some((reg) =>
          ['Approved - Payment Pending', 'Payment Submitted', 'Payment Verified', 'Fully Approved'].includes(reg.registration_status)
        );
      },
      error: () => {
        this.showDropCourseMenu = false;
      }
    });
  }

  get role(): 'student' | 'admin' {
    if (typeof window === 'undefined') {
      return 'student';
    }
    const raw = window.localStorage.getItem('cams_user');
    if (!raw) {
      return 'student';
    }
    return JSON.parse(raw).role === 'admin' ? 'admin' : 'student';
  }

  get userName(): string {
    if (typeof window === 'undefined') {
      return 'User';
    }
    const raw = window.localStorage.getItem('cams_user');
    if (!raw) {
      return 'User';
    }
    return JSON.parse(raw).name || 'User';
  }

  get basePath(): string {
    return this.role === 'admin' ? '/admin' : '/student';
  }

  get menu(): Array<{ label: string; path: string }> {
    if (this.role === 'admin') {
      return [
        { label: 'Dashboard', path: 'dashboard' },
        { label: 'Students', path: 'students' },
        { label: 'Courses', path: 'courses' },
        { label: 'Registrations', path: 'applications' },
        { label: 'Payment Verifications', path: 'payment-verifications' },
        { label: 'Course Drop Requests', path: 'drop-requests' },
        { label: 'Reports', path: 'reports' },
        { label: 'Settings', path: 'dashboard' }
      ];
    }

    const studentMenu = [
      { label: 'Dashboard', path: 'dashboard' },
      { label: 'Personal Details', path: 'dashboard' },
      { label: 'Upload Documents', path: 'documents' },
      { label: 'Register Course', path: 'apply-course' },
      { label: 'My Registrations', path: 'applications' },
      { label: 'Payments', path: 'payments' }
    ];

    if (this.showDropCourseMenu) {
      studentMenu.push({ label: 'Drop Course', path: 'drop-course' });
    }

    studentMenu.push(
      { label: 'Notifications', path: 'dashboard' },
      { label: 'Settings', path: 'dashboard' }
    );

    return studentMenu;
  }

  logout() {
    if (typeof window !== 'undefined') {
      window.localStorage.removeItem('cams_user');
    }
    this.router.navigateByUrl('/');
  }
}
