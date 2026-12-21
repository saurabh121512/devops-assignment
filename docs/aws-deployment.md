# AWS deployment approach (documented, not deployed)

```mermaid
flowchart LR
  GH[GitHub] --> GA[GitHub Actions] --> ECR[Amazon ECR] --> ECS[ECS Fargate tasks]
  U[User] --> ALB[Load Balancer] --> ECS
  ECS --> CW[CloudWatch Logs]
```

**Runtime:** ECS on Fargate. There are no servers to manage and it is simpler than EKS for one small service.

**Image flow:** GitHub Actions assumes an IAM role through OIDC (no stored access keys), logs in to ECR, and pushes the image tagged with the commit SHA.

**Deploy:** register a new task definition revision with that image and update the ECS service (2 tasks). ECS does a rolling update. Roll back by selecting the previous revision.

**IAM:** a deploy role for GitHub (ECR push, ECS update), a task execution role (ECR pull, write logs), and a task role only if the app calls AWS.

**Network:** a VPC across 2 availability zones. The load balancer is in public subnets; tasks are in private subnets, with NAT or VPC endpoints to reach ECR and CloudWatch.

**Security Groups:** the load balancer allows 443 from the internet. Tasks allow 8000 only from the load balancer's group.

**Access:** an Application Load Balancer with an HTTPS certificate from ACM, health checking `/health`.

**Monitoring:** the `awslogs` driver sends container logs to CloudWatch. Add alarms for 5xx errors, unhealthy targets, CPU and memory.
