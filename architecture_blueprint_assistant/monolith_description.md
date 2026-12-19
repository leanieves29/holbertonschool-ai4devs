# Monolithic Architecture

EcoRide runs as one backend application. All modules share the same codebase, are deployed together and use one central database.

- **Frontend App**: Mobile apps (iOS and Android) and a web dashboard that riders, drivers, corporate clients and administrators use.  
- **Backend Monolith**: The single application that receives every request from the frontend and routes it to the right module.  
- **Authentication Module**: Manages login, sessions and access rules for each user type.  
- **Ride Matching Module**: Core logic for pairing riders and drivers, using the sustainability score and EV preference.  
- **Carbon Tracking and Rewards Module**: Calculates the carbon footprint of each trip and manages eco-points and impact reports.  
- **Group Ride Coordination Module**: Schedules recurring commutes and plans routes with several pickup and drop-off points.  
- **Payments Module**: Handles pricing, transactions and carbon offset purchases through an external payment gateway.  
- **Driver Verification and Ratings Module**: Checks drivers and vehicles and stores safety and sustainability ratings.  
- **Notification Service**: Sends ride updates and alerts to users by push message and email.  
- **Central Database**: Stores all data in one place: users, rides, payments, ratings and carbon records.  
- **External Services**: A payment gateway for transactions and a mapping service for routes and GPS data.  
