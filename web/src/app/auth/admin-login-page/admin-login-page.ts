import { Component } from '@angular/core';
import { AdminLogin } from '../../components/admin-login/admin-login';

@Component({
  selector: 'app-admin-login-page',
  standalone: true,
  imports: [AdminLogin],
  template: `<app-admin-login></app-admin-login>`
})
export class AdminLoginPage {}
