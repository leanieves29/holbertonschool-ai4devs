# User Stories

### User Story 1
As a corporate employee, I want to find colleagues with similar commute routes and schedules so that I can share rides and cut my commuting costs.

**Acceptance Criteria**:
- User enters their home location, work location and usual commute times.  
- System shows matches whose route is within 2 miles of the user's route.  
- Each match shows a compatibility score and can be requested in one tap.  

**Priority**: MVP

### User Story 2
As a corporate employee, I want to log in with my company account so that I can use the platform without creating another password.

**Acceptance Criteria**:
- User signs in through the company's single sign-on (SSO) provider.  
- Only verified employees from the company directory can access the platform.  
- A user who leaves the company loses access automatically.  

**Priority**: MVP

### User Story 3
As a driver, I want to set my vehicle capacity and ride preferences so that I only get matched with passengers who fit my car and my needs.

**Acceptance Criteria**:
- Driver sets the number of free seats and preferences such as no smoking or quiet ride.  
- System never matches more passengers than there are free seats.  
- Driver can change the settings at any time and new matches use the update.  

**Priority**: MVP

### User Story 4
As a carpool participant, I want to message my carpool group and get schedule notifications so that I can plan reliable commutes.

**Acceptance Criteria**:
- Members of a carpool can send and read messages inside the app.  
- All members get a notification when someone changes or cancels a ride.  
- Notifications arrive within 1 minute of the change.  

**Priority**: High

### User Story 5
As a carpool participant, I want my carpool to sync with my work calendar so that my ride times stay correct when my schedule changes.

**Acceptance Criteria**:
- User can connect a corporate calendar such as Outlook or Google Calendar.  
- Rides appear in the calendar and update when the schedule changes.  
- System suggests a new match when the user's schedule moves by more than 30 minutes.  

**Priority**: High

### User Story 6
As a sustainability officer, I want to see the CO2 saved by carpooling so that I can measure progress toward our environmental goals.

**Acceptance Criteria**:
- System calculates the CO2 saved for each completed trip.  
- Dashboard shows monthly and yearly totals for the whole company.  
- Report can be exported for the company's sustainability reporting.  

**Priority**: High

### User Story 7
As an HR manager, I want to see how much employees save by carpooling so that I can show the benefit of the wellness program.

**Acceptance Criteria**:
- System shows savings per employee and for the whole company.  
- Savings are compared with the cost of driving alone and public transport.  
- Report shows employee satisfaction scores collected after rides.  

**Priority**: Medium

### User Story 8
As a facility manager, I want to reserve parking spots for carpoolers so that I can reduce parking demand and encourage sharing.

**Acceptance Criteria**:
- Manager can mark a number of parking spots as carpool-only.  
- Only users with an active carpool can use those spots.  
- Manager can see how many spots are used each day.  

**Priority**: Medium

### User Story 9
As an IT administrator, I want to manage user roles and access so that the platform follows our company's security policies.

**Acceptance Criteria**:
- Administrator can assign roles such as employee, manager and administrator.  
- Each role can only see the pages and data allowed for it.  
- Every change to a role is recorded in an access log.  

**Priority**: Medium

### User Story 10
As a carpool participant, I want to add an emergency contact and a backup plan so that I am safe if a ride falls through.

**Acceptance Criteria**:
- User can save at least one emergency contact in their profile.  
- If a driver cancels, the system suggests another ride or a backup option.  
- Emergency contact details are visible only to the user and the company administrator.  

**Priority**: Low
