import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { Router, RouterLink, RouterOutlet } from '@angular/router';

@Component({
  selector: 'app-portal-layout',
  standalone: true,
  imports: [CommonModule, RouterOutlet, RouterLink],
  templateUrl: './portal-layout.html',
  styleUrl: './portal-layout.css'
})
export class PortalLayout {
  sidebarCollapsed = false;

  constructor(private router: Router) {}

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
        { label: 'Applications', path: 'applications' },
        { label: 'Reports', path: 'reports' },
        { label: 'Settings', path: 'dashboard' }
      ];
    }

    return [
      { label: 'Dashboard', path: 'dashboard' },
      { label: 'Apply Course', path: 'apply-course' },
      { label: 'Applications', path: 'applications' },
      { label: 'Documents', path: 'documents' },
      { label: 'Settings', path: 'dashboard' }
    ];
  }

  logout() {
    if (typeof window !== 'undefined') {
      window.localStorage.removeItem('cams_user');
    }
    this.router.navigateByUrl('/');
  }
}
