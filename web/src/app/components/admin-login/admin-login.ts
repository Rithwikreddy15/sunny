import { Component } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';

import { AuthService } from '../../services/auth';

@Component({
  selector: 'app-admin-login',
  standalone: true,
  imports: [FormsModule],
  templateUrl: './admin-login.html',
  styleUrl: './admin-login.css'
})
export class AdminLogin {
  registerData: any = { name: '', email: '', password: '' };
  loginData: any = { email: '', password: '' };

  constructor(private authService: AuthService, private router: Router) {}

  registerAdmin() {
    this.authService.adminRegister(this.registerData).subscribe({
      next: (response: any) => alert(response.message),
      error: (error) => alert(error.error?.message || 'Admin register failed')
    });
  }

  loginAdmin() {
    this.authService.adminLogin(this.loginData).subscribe({
      next: (response: any) => {
        window.localStorage.setItem('cams_user', JSON.stringify(response.user));
        alert(response.message);
        this.router.navigateByUrl('/admin/dashboard');
      },
      error: (error) => alert(error.error?.message || 'Admin login failed')
    });
  }
}
