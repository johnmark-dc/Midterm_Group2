# ITEC111 Lab Exam – Campus Coffee Orders API (GROUP 2)

**Group Members:**  
- Abelita, Czyrell Gwen R.  
- Dela Cruz, John Mark C.  
- Fortaliza, Destine April D.

---

## Overview

This project is a simple **REST API** made using **FastAPI** for our ITEC111 Lab Exam.  
The API manages coffee orders for a school café.  


## How to Run the Project

1. Install all required libraries:
```bash
pip install -r requirements.txt
````

2. Run the FastAPI server:

```bash
uvicorn group2:app --reload
```

3. Open the API in your browser:

```
http://localhost:8000
```

4. Swagger UI (API Documentation):

```
http://localhost:8000/docs
```

## API Endpoints

### **1. POST /orders – Create a New Order**

Creates a new drink order.
Default status: **queued**

**Sample Request Body:**

```json
{
  "customer": "John Mark",
  "drink": "Salted Caramel",
  "size": "large",
  "notes": ["extra shot", "no sugar"]
}
```

**Sample Response:**

```json
{
  "id": 1,
  "customer": "John Mark",
  "drink": "Salted Caramel",
  "size": "large",
  "notes": ["extra shot", "no sugar"],
  "status": "queued"
}
```

---

### **2. GET /orders – View All Orders**

Optional filters:

* `status=queued|brewing|ready|picked_up`
* `skip=` (default 0)
* `limit=` (default 5)

**Example:**

```
/orders?status=ready&limit=3
```

---

### **3. GET /orders/{id} – Get One Order**

Fetches one order by its ID.

If not found:

```json
{ "detail": "Order not found" }
```

---

### **4. PUT /orders/{id} – Update an Order**

Replaces the whole order.
You must provide all fields.

**Sample Request:**

```json
{
  "customer": "Destine April",
  "drink": "Iced Vanilla Cold Foam Coffee Jelly Black Tea",
  "size": "large",
  "notes": ["less jelly"],
  "status": "brewing"
}
```

---

### **5. DELETE /orders/{id} – Delete an Order**

Deletes an order by ID.

Success → `204 No Content`
Not found → `"Order not found"`

---

## Data Models

### **Sizes**

* small
* medium
* large

### **Statuses**

* queued (default)
* brewing
* ready
* picked_up

---

## Status Codes Used

* **200 OK** – Success (GET/PUT)
* **201 Created** – New data created (POST)
* **204 No Content** – Successfully deleted
* **404 Not Found** – ID doesn’t exist
* **422 Unprocessable Entity** – Validation error

---

## Input Validation

FastAPI checks the following:

* Valid size and status
* Customer and drink must be provided
* Notes (if any) must be a list of strings

