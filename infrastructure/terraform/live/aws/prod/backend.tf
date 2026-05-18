terraform {
  backend "s3" {
    bucket         = "platform-observability-prod-state"
    key            = "live/aws/prod/terraform.tfstate"
    region         = "us-east-1"
    dynamodb_table = "platform-observability-tf-locks"
    encrypt        = true
    kms_key_id     = "alias/platform-observability-storage"
  }
}
