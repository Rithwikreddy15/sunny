import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';

@Injectable({
  providedIn: 'root'
})
export class AuthService {
  baseUrl = 'http://127.0.0.1:5000';

  constructor(private http: HttpClient) {}

  studentLogin(data: any) {
    return this.http.post(`${this.baseUrl}/auth/student/login`, data);
  }

  adminRegister(data: any) {
    return this.http.post(`${this.baseUrl}/auth/admin/register`, data);
  }

  adminLogin(data: any) {
    return this.http.post(`${this.baseUrl}/auth/admin/login`, data);
  }
}
