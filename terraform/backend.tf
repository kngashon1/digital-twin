terraform {
  backend "s3" {
    bucket = "twin-terraform-state-417845783552"
    key    = "dev/terraform.tfstate"
    region = "us-east-1"
  }
}
