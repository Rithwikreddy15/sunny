import { Component } from '@angular/core';
import { ApplicationList } from '../../components/application-list/application-list';

@Component({
  selector: 'app-student-applications-page',
  standalone: true,
  imports: [ApplicationList],
  template: `<app-application-list></app-application-list>`
})
export class StudentApplicationsPage {}
