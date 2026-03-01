# Hotel Management System – System Design Case Study

This repository demonstrates end-to-end system design for a Hotel Management System,  
covering requirement analysis, domain modeling, system design concepts, and a clean Python implementation.

---

## 🧠 What This Project Demonstrates
- Actor and use-case identification
- Functional and non-functional requirement analysis
- Domain-driven class modeling
- Object-oriented design with enums and interfaces
- Thread-safe singleton system controller
- Extensible payment processing design
- Clean, readable Python code

---

## 🏗️ System Design Breakdown
- Actors: Guest, Staff, Admin, Payment Gateway
- Core Entities: Guest, Room, Reservation, Payment
- Design Patterns: Singleton, Strategy (Payment), Encapsulation
- Concurrency Handling: Thread locks for booking consistency

---

## 📂 Repository Structure
- `/docs` – System design explanation and decisions
- `/diagrams` – UML diagrams (class & use case)
- `/src` – Python implementation
- `demo.py` – Example system flow

---

## 🖼️ System Class Diagram

<p align="center">
  <img src="diagrams/hotel_management_class_diagram.png" alt="Hotel Management System Class Diagram" width="800" style="border-radius: 12px; box-shadow: 0 0 20px rgba(130, 150, 180, 0.7);" />
</p>

*Figure: Hotel Management System Class Diagram illustrating core entities and relationships*

---

## 🚀 How to Run
```bash
python src/demo.py
