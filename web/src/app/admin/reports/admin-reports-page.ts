import { Component } from '@angular/core';

@Component({
  selector: 'app-admin-reports-page',
  standalone: true,
  template: `
    <div class="card p-4">
      <h4>Reports Center</h4>
      <p>Export-ready admission and student reports will be generated here.</p>
      <ul>
        <li>Student reports</li>
        <li>Admission status reports</li>
        <li>Department-wise analytics</li>
      </ul>
    </div>
  `
})
export class AdminReportsPage {}
