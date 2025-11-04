## **Knowledge Graph TD2 Toscane CESBRON DARNAUD** ##

**Screenshot of Neo4j Browser showing:**

<ins>Constraints</ins>
<img width="1013" height="511" alt="Capture d’écran 2025-11-03 à 17 04 56" src="https://github.com/user-attachments/assets/02306bc5-68ae-47d4-8129-06679bce2f3e" />

<ins>At least 3 queries with output</ins>
<img width="1015" height="465" alt="Capture d’écran 2025-11-03 à 17 05 28" src="https://github.com/user-attachments/assets/71ed0219-6417-4187-bada-501037ead859" />
<img width="1000" height="472" alt="Capture d’écran 2025-11-03 à 17 05 37" src="https://github.com/user-attachments/assets/a7b03155-5cd4-4867-805f-457863d939ff" />
<img width="999" height="446" alt="Capture d’écran 2025-11-03 à 17 05 46" src="https://github.com/user-attachments/assets/e4e07218-2563-4627-b23e-4cf280837b9a" />


**Output of:curl "http://localhost:8000/health"**

<img width="1069" height="1069" alt="Capture d’écran 2025-11-03 à 15 33 32" src="https://github.com/user-attachments/assets/bea10b29-339f-42a5-b67b-6d3a1a08e284" />

  
**Short note (max 200 words) answering:**

<ins>Which recommendation strategy you can implement?</ins>  
Based on the customer–product graph, I would implement a collaborative filtering strategy. It would recommend products to a user based on the behavior of similar users, for example, “customers who bought X also viewed Y.” With Neo4j’s it is easier to find graph relationships and connections.

<ins>What’s improvements you’d make for transforming this mini project into production ready code ?</ins>  
To make this project ready for production, I would improve the structure of the code, add error handling and data validation to make it more reliable. I would also secure the API with authentication and logging, and make sure all containers (FastAPI, database, ETL) run smoothly with Docker. Finally, I would automate the ETL updates and deploy everything to a cloud platform for easy maintenance and scalability.
