# Python CMS Blog Internship Report

## Project Overview

The Python CMS Blog Project is a full stack web application that allows users to create and manage blog content from a protected dashboard. Public visitors can view published blogs.

## Problem Statement

Organizations need a simple content management system where non-technical users can publish blogs without editing source code.

## Objectives

- Build a Python web application using Flask
- Implement register and login
- Store blog content in MongoDB
- Create protected dashboard pages
- Add create, edit, delete, and publish features
- Support image uploads
- Prepare the project for deployment

## Technologies Used

- Python
- Flask
- Jinja2
- MongoDB
- PyMongo
- HTML
- CSS
- JavaScript

## System Design

The browser sends requests to Flask routes. Flask renders Jinja templates for public and dashboard pages. MongoDB stores users and blogs. Sessions keep users logged in.

## Implementation

The application is organized into auth and blog modules. The auth module handles register, login, logout, password hashing, and sessions. The blog module handles public blog pages, dashboard listing, blog creation, editing, deletion, image uploads, and section ordering.

## Result

The completed project gives you a Python-based CMS with public pages and admin dashboard functionality.

## Future Scope

- Add comments
- Add role-based admin permissions
- Add API routes
- Add Cloudinary image storage
- Add SEO fields
- Add automated tests
