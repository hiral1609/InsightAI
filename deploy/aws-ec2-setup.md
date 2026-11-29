# Deploying InsightAI to AWS EC2 + S3

## 1. AWS S3 Bucket Setup
1. Create an S3 bucket (e.g., `insightai-prod-datasets`) with **Block all public access** enabled.
2. Enable server-side encryption (SSE-S3 / AES-256).
3. Create an IAM user or EC2 Instance Profile role with `s3:PutObject`, `s3:GetObject`, `s3:DeleteObject` scoped to `arn:aws:s3:::insightai-prod-datasets/*`.

## 2. Launch AWS EC2 Instance
- AMI: Ubuntu 24.04 LTS
- Instance type: `t3.medium` (2 vCPU, 4 GB RAM recommended for XGBoost + Celery + Postgres)
- Security Group inbound rules:
  - SSH (`22`) from your IP
  - HTTP (`80`) from `0.0.0.0/0`
  - HTTPS (`443`) from `0.0.0.0/0`

## 3. Install Docker & Docker Compose on EC2
```bash
sudo apt-get update && sudo apt-get install -y ca-certificates curl nginx certbot python3-certbot-nginx
curl -fsSL https://get.docker.com | sudo sh
sudo usermod -aG docker $USER
```

## 4. Configure Environment Variables
Clone the repository onto `/opt/insightai` and create `.env`:
```env
ENVIRONMENT=production
SECRET_KEY=<generate-with-openssl-rand-hex-32>
STORAGE_BACKEND=s3
AWS_REGION=us-east-1
AWS_S3_BUCKET=insightai-prod-datasets
AWS_ACCESS_KEY_ID=<your-access-key-or-omit-if-using-iam-role>
AWS_SECRET_ACCESS_KEY=<your-secret-key-or-omit-if-using-iam-role>
LLM_PROVIDER=openai
LLM_API_KEY=<optional-api-key>
```

## 5. Start Services with Docker Compose
```bash
cd /opt/insightai
docker compose up -d --build
```

## 6. Configure Reverse Proxy & HTTPS (Let's Encrypt)
```bash
sudo cp deploy/nginx/insightai.conf /etc/nginx/sites-available/insightai
sudo ln -s /etc/nginx/sites-available/insightai /etc/nginx/sites-enabled/insightai
sudo nginx -t && sudo systemctl reload nginx
sudo certbot --nginx -d insightai.yourdomain.com
```
