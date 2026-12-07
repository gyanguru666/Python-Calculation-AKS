variable "resource_group_name" {
  type    = string
  default = "rg-py-calc-aks"
}

variable "location" {
  type    = string
  default = "Central India"
}

variable "cluster_name" {
  type    = string
  default = "aks-py-calc-demo"
}

variable "dns_prefix" {
  type    = string
  default = "pycalcdemo"
}