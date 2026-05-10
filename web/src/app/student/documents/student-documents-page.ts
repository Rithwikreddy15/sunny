import { Component } from '@angular/core';
import { DocumentUpload } from '../../components/document-upload/document-upload';

@Component({
  selector: 'app-student-documents-page',
  standalone: true,
  imports: [DocumentUpload],
  template: `<app-document-upload></app-document-upload>`
})
export class StudentDocumentsPage {}
