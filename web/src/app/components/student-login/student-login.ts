import { Component } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';

import { AuthService } from '../../services/auth';

@Component({
  selector: 'app-student-login',
  standalone: true,
  imports: [FormsModule],
  templateUrl: './student-login.html',
  styleUrl: './student-login.css'
})
export class StudentLogin {
  formData: any = {
    email: '',
    password: ''
  };

  constructor(private authService: AuthService, private router: Router) {}

  login() {
    this.authService.studentLogin(this.formData).subscribe({
      next: (response: any) => {
        window.localStorage.setItem('cams_user', JSON.stringify(response.user));
        alert(response.message);
        this.router.navigateByUrl('/student/dashboard');
      },
      error: (error) => {
        alert(error.error?.message || 'Login failed');
      }
    });
  }
}
