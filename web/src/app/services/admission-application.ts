import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';

@Injectable({
  providedIn: 'root'
})
export class AdmissionApplicationService {
  baseUrl = 'http://127.0.0.1:5000';

  constructor(private http: HttpClient) {}

  createApplication(data: any) {
    return this.http.post(`${this.baseUrl}/registrations`, data);
  }

  getApplications(studentId?: number, status?: string) {
    const params: string[] = [];
    if (studentId) {
      params.push(`student_id=${studentId}`);
    }
    if (status) {
      params.push(`registration_status=${encodeURIComponent(status)}`);
    }
    const query = params.length ? `?${params.join('&')}` : '';
    return this.http.get(`${this.baseUrl}/registrations${query}`);
  }

  updateApplication(applicationId: number, data: any) {
    return this.http.put(`${this.baseUrl}/registrations/${applicationId}`, data);
  }

  deleteApplication(applicationId: number) {
    return this.http.delete(`${this.baseUrl}/registrations/${applicationId}`);
  }

  downloadRegistrationPdf(registrationId: number) {
    return this.http.get(`${this.baseUrl}/registrations/${registrationId}/pdf`, { responseType: 'blob' });
  }
}
