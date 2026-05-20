import { Component } from '@angular/core';
import { AdminDropRequests } from './admin-drop-requests';

@Component({
  selector: 'app-admin-drop-requests-page',
  standalone: true,
  imports: [AdminDropRequests],
  template: `<app-admin-drop-requests></app-admin-drop-requests>`
})
export class AdminDropRequestsPage {}
