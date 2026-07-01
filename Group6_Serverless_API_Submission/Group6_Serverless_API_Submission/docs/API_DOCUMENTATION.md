# API Documentation

Base endpoint: `https://6g72ehjoij.execute-api.us-east-1.amazonaws.com/default/student-course-api`

## GET - Retrieve Students
Returns all student records.

## POST - Add Student
Sample body:
```json
{
  "name": "Richmond Fiadzoe",
  "programme": "Computer Science",
  "level": "400",
  "course": "Cloud Computing"
}
```

## PUT - Update Student
Sample body:
```json
{
  "ID": "paste-student-id-here",
  "name": "Richmond Fiadzoe",
  "programme": "Computer Science",
  "level": "400",
  "course": "Cloud Security"
}
```

## DELETE - Delete Student
Sample body:
```json
{
  "ID": "paste-student-id-here"
}
```
