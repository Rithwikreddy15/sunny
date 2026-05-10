import { Component } from '@angular/core';
import { ApplicationList } from '../../components/application-list/application-list';

@Component({
  selector: 'app-admin-applications-page',
  standalone: true,
  imports: [ApplicationList],
  template: `<app-application-list></app-application-list>`
})
export class AdminApplicationsPage {}
