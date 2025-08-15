# 🏗️ Construction Hardware & Material Management System

A comprehensive Django-based system for managing construction materials, inventory, and financial transactions using Django Ledger.

## ✨ Features

### 📦 Material Management
- **Complete CRUD Operations**: Create, Read, Update, and Delete construction materials
- **Categorized Materials**: Organize materials by type (Cement, Steel Rod, Concrete Block, Sand, etc.)
- **Multiple Units**: Support for various units of measure (kg, piece, bag, ton, m³, etc.)
- **Stock Tracking**: Real-time inventory levels with minimum stock alerts
- **Price Management**: Track unit prices and calculate total inventory value

### 💰 Financial Management with Django Ledger
- **Stock Transactions**: Record stock in (purchases) and stock out (usage)
- **Automatic Updates**: Real-time stock quantity updates after each transaction
- **Transaction History**: Complete audit trail of all material movements
- **Reference Tracking**: Link transactions to invoices, POs, and projects
- **Supplier Management**: Track material sources and suppliers

### 📊 Dashboard & Analytics
- **Overview Statistics**: Total materials, inventory value, low stock alerts
- **Category Summary**: Breakdown by material categories
- **Recent Transactions**: Latest stock movements
- **Quick Actions**: Fast access to common operations

### 🔍 Advanced Search & Filtering
- **Multi-criteria Search**: Find materials by name, category, unit, or status
- **Price Range Filtering**: Filter by minimum and maximum prices
- **Stock Status Filtering**: View materials by stock level (In Stock, Low Stock, Out of Stock)
- **Transaction Filtering**: Filter transactions by type, material, or date

### 🎨 Modern User Interface
- **Bootstrap 5**: Responsive design that works on all devices
- **Bootstrap Icons**: Professional iconography throughout the interface
- **Interactive Tables**: Sortable, paginated data tables
- **Form Validation**: Client and server-side validation
- **Responsive Design**: Mobile-friendly interface

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)
- Virtual environment (recommended)

### Step 1: Clone the Repository
```bash
git clone <your-repository-url>
cd construction-management
```

### Step 2: Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Database Setup
The system uses SQLite by default for development. For production, you can configure PostgreSQL in `settings.py`.

### Step 5: Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 6: Create Superuser
```bash
python manage.py createsuperuser
```

### Step 7: Run the Development Server
```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## 📱 Usage

### Dashboard
- View overview statistics and recent transactions
- Access quick actions for common tasks
- Monitor low stock materials and out-of-stock items

### Materials Management
1. **Add New Material**: Click "Add Material" button
2. **Edit Material**: Use the edit button in the materials list
3. **Delete Material**: Use the delete button (only if no transactions exist)
4. **Search & Filter**: Use the search form to find specific materials

### Transactions
1. **Stock In**: Record new purchases or deliveries
2. **Stock Out**: Record material usage or sales
3. **View History**: Browse complete transaction history
4. **Filter Transactions**: Filter by type, material, or date

### Admin Interface
Access the Django admin at `/admin/` to manage:
- Materials and their properties
- Transaction records
- User accounts and permissions

## 🏗️ System Architecture

### Models
- **Material**: Core material information (name, category, unit, price, stock)
- **MaterialTransaction**: Stock movement records with financial data

### Views
- **Dashboard**: Overview and statistics
- **Material CRUD**: Create, read, update, delete materials
- **Transaction Management**: Handle stock in/out operations
- **Search & Filtering**: Advanced material and transaction search

### Templates
- **Base Template**: Common layout and navigation
- **Dashboard**: Overview and quick actions
- **Material Views**: List, detail, create, edit forms
- **Transaction Views**: List, detail, create forms

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the project root:
```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3
```

### Database Configuration
For PostgreSQL production use:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'construction_db',
        'USER': 'db_user',
        'PASSWORD': 'db_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## 📊 Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)
*Overview of materials, inventory value, and recent transactions*

### Materials List
![Materials List](screenshots/materials-list.png)
*Complete list of materials with search and filtering options*

### Material Detail
![Material Detail](screenshots/material-detail.png)
*Detailed view of material information and transaction history*

### Transaction Form
![Transaction Form](screenshots/transaction-form.png)
*Form for recording stock in/out transactions*

### Admin Interface
![Admin Interface](screenshots/admin-interface.png)
*Django admin for managing materials and transactions*

## 🧪 Testing

Run the test suite:
```bash
python manage.py test
```

## 🚀 Deployment

### Production Settings
1. Set `DEBUG = False` in `settings.py`
2. Configure production database
3. Set `ALLOWED_HOSTS` to your domain
4. Configure static files serving
5. Set up HTTPS

### Static Files
```bash
python manage.py collectstatic
```

### Database Backup
```bash
python manage.py dumpdata > backup.json
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Django**: The web framework for perfectionists with deadlines
- **Django Ledger**: Financial management and accounting framework
- **Bootstrap**: Front-end framework for responsive web design
- **Bootstrap Icons**: Beautiful, free icons for web projects

## 📞 Support

For support and questions:
- Create an issue in the GitHub repository
- Contact the development team
- Check the documentation

## 🔄 Version History

- **v1.0.0** - Initial release with core functionality
  - Material management (CRUD)
  - Transaction tracking
  - Dashboard and analytics
  - Search and filtering
  - Responsive UI

## 🎯 Roadmap

- [ ] Advanced reporting and analytics
- [ ] Barcode/QR code integration
- [ ] Mobile app development
- [ ] API endpoints for external integrations
- [ ] Multi-warehouse support
- [ ] Automated reorder notifications
- [ ] Export to Excel/PDF
- [ ] Email notifications
- [ ] User role management
- [ ] Audit logging

---

**Built with ❤️ using Django and Django Ledger**
