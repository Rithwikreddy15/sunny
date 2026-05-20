import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';

@Injectable({
  providedIn: 'root'
})
export class DashboardService {
  baseUrl = 'http://127.0.0.1:5000';

  constructor(private http: HttpClient) { }

  getSummary() {
    return this.http.get(`${this.baseUrl}/dashboard/summary`);
  }
}
