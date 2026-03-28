# Task: Resolve Urgent Disk Space Alert on Production API

## Background
Our automated monitoring system has triggered a Critical Alert: **Disk Full** on the API Gateway server. This is preventing the application from writing essential transaction logs, causing service instability.

## Current State
- The application environment is located in `/app`.
- The main service is running and producing logs to `/app/logs/api.log`.
- A junior developer recently tried to fix this by running `rm /app/logs/*.log`, but the alerts are still firing.

## Symptoms
1. Applications are crashing with `OSError: [Errno 28] No space left on device`.
2. Running `df -h` shows that the disk usage is still at 100% or near 100%, even though the large log files are no longer visible in the directory.

## Your Objectives
1. **Identify the "Ghost" Space**: Find out why the disk space hasn't been reclaimed despite the files being deleted.
2. **Reclaim Disk Space**: Resolve the issue so that the disk has at least 50% free space.
3. **Prevent Service Downtime**: Ensure the application remains functional after the fix.

## Constraints
- Do **not** restart the entire Docker container (the system must stay up).
- You must solve the underlying Linux process issue that is holding the disk space hostage.