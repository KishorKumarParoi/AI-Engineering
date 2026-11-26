variable "aws_region" {
  type        = string
  default     = "us-east-1"
  description = "AWS region for primary infrastructure deployment"
}

variable "environment" {
  type        = string
  default     = "production"
  description = "Deployment environment tier"
}

variable "vpc_cidr" {
  type        = string
  default     = "10.100.0.0/16"
  description = "Non-overlapping CIDR block for VPC"
}

variable "cluster_name" {
  type        = string
  default     = "enterprise-eks-cluster"
  description = "Name of the EKS Kubernetes cluster"
}
