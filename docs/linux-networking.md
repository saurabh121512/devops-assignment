# Linux and networking

| Need | Command |
|---|---|
| CPU and memory | `top`, `free -h` |
| Disk | `df -h`, `du -sh *` |
| Processes | `ps aux` |
| Listening ports | `ss -tulpn` |
| Interfaces and routes | `ip addr`, `ip route` |
| Logs | `docker logs <id>`, `kubectl logs deploy/devops-app`, `journalctl -u docker` |

- **127.0.0.1 vs 0.0.0.0:** the first accepts connections only from the same machine or container. The second listens on all IPv4 interfaces, so the app binds to it.
- **Public vs private IP:** public is reachable over the internet; private only inside a network such as a VPC.
- **Host vs container port:** in `-p 8080:8000`, 8080 is on the host and 8000 is in the container.
- **TCP and HTTP:** TCP makes a reliable connection; HTTP sends requests and responses over it. 200 is success, 4xx a client error, 5xx a server error.
- **Security Groups:** stateful firewalls on AWS resources. They have allow rules only, and reply traffic is allowed automatically.
