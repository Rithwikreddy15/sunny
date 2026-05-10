import { Component } from '@angular/core';
import { Router } from '@angular/router';

@Component({
  selector: 'app-logout',
  standalone: true,
  template: `<div class="container mt-5 text-center"><p>Logging out...</p></div>`
})
export class Logout {
  constructor(private router: Router) {
    localStorage.removeItem('cams_user');
    this.router.navigateByUrl('/');
  }
}
