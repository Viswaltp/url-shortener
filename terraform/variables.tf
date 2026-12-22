variable "location" {
  type    = string
  default = "centralindia"
}

variable "resource_group_name" {
  type    = string
  default = "rg-url-shortener"
}

variable "acr_name" {
  description = "Must be globally unique, lowercase letters and numbers only"
  type        = string
  default     = "urlshortenerviswal01"
}
