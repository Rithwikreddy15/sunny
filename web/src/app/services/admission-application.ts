import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';

@Injectable({
  providedIn: 'root'
})
export class AdmissionApplicationService {
  baseUrl = 'http://127.0.0.1:5000';

  constructor(private http: HttpClient) {}

  createApplication(data: any) {
    return this.http.post(`${this.baseUrl}/applications`, data);
  }

  getApplications(studentId?: number) {
    const query = studentId ? `?student_id=${studentId}` : '';
    return this.http.get(`${this.baseUrl}/applications${query}`);
  }

  updateApplication(applicationId: number, data: any) {
    return this.http.put(`${this.baseUrl}/applications/${applicationId}`, data);
  }

  deleteApplication(applicationId: number) {
    return this.http.delete(`${this.baseUrl}/applications/${applicationId}`);
  }
}
