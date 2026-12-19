# Microservices Architecture

EcoRide is split into independent services. Each service owns its own database, can be deployed and scaled on its own, and talks to the others through the API Gateway, direct REST calls or a message queue.

- **API Gateway**: Single entry point for the mobile apps and web dashboard. Routes each request to the right service and checks tokens.  
- **Auth Service**: Manages login, sessions and roles for riders, drivers, corporate clients and administrators.  
- **Ride Matching Service**: Core logic for pairing riders and drivers using the sustainability score and EV preference. Calls the Driver Service and the Carbon Service, and uses an external mapping service for routes.  
- **Carbon and Rewards Service**: Calculates the carbon footprint of each trip, manages eco-points and builds impact reports.  
- **Group Ride Service**: Schedules recurring commutes and plans routes with several pickup points. Asks the Ride Matching Service to find matches.  
- **Payment Service**: Handles pricing, charges and carbon offset purchases through an external payment gateway.  
- **Driver Verification and Ratings Service**: Checks drivers and vehicles and stores safety and sustainability ratings.  
- **Notification Service**: Sends ride updates and alerts by push message and email when events arrive from the queue.  
- **Analytics and Reporting Service**: Collects usage data for dashboards and corporate sustainability reports.  
- **Message Queue**: Carries events (ride, payment and rating events) between services without making them wait for each other.  
- **Database per Service**: Each service keeps its own data and no other service reads it directly.  
- **External Services**: A payment gateway and a mapping service, outside the system.  

## How the services interact

- **Direct calls (REST)**: Ride Matching asks the Driver Service whether a driver is verified and asks the Carbon Service for the carbon score. Group Ride asks Ride Matching for matches.  
- **Events (message queue)**: Ride, payment and rating events go to the queue. Notification, Carbon and Analytics read them, so the sender does not need to know who is listening.  
