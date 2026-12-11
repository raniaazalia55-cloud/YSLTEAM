<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Home Dashboard - IPD System</title>
    <!-- Bootstrap 5 CSS -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <!-- Bootstrap Icons -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.10.5/font/bootstrap-icons.css" rel="stylesheet">
    <!-- Chart.js CDN -->
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

    <style>
        body { font-family: 'Segoe UI', Arial, sans-serif; background-color: #f4f6f9; font-size: 12px; margin: 0; }
        
        /* Sidebar Styling */
        .sidebar { width: 220px; position: fixed; top: 0; bottom: 0; left: 0; background-color: #ffffff; border-right: 1px solid #e5e9f0; z-index: 100; padding: 15px 10px; display: flex; flex-direction: column; justify-content: space-between; }
        .sidebar-brand { font-size: 24px; font-weight: 800; text-align: center; margin-bottom: 20px; }
        .sidebar-brand .text-i { color: #1b5e20; }
        .sidebar-brand .text-p { color: #2e7d32; }
        .sidebar-brand .text-d { color: #4caf50; }
        
        .sidebar-menu { list-style: none; padding: 0; margin: 0; }
        .sidebar-menu li { margin-bottom: 4px; }
        .sidebar-menu li a { display: flex; align-items: center; padding: 8px 12px; color: #495057; text-decoration: none; font-size: 11px; font-weight: 600; border-radius: 6px; }
        .sidebar-menu li a i { font-size: 15px; margin-right: 10px; color: #2e7d32; width: 20px; text-align: center; }
        .sidebar-menu li a:hover { background-color: #e8f5e9; color: #1b5e20; }
        .sidebar-menu li a.active { background-color: #c8e6c9; color: #1b5e20; font-weight: 700; }
        
        .btn-logout-sidebar { width: 100%; border: 1px solid #dc3545; color: #dc3545; background: #fff; padding: 6px; border-radius: 6px; font-weight: 600; font-size: 11px; text-align: center; text-decoration: none; display: flex; align-items: center; justify-content: center; gap: 6px; }
        .btn-logout-sidebar:hover { background-color: #dc3545; color: #fff; }

        /* Main Area */
        .main-container { margin-left: 220px; padding: 20px 30px; }
        
        /* Top Navigation Bar */
        .top-navbar { display: flex; justify-content: space-between; align-items: center; margin-bottom: 25px; }
        .top-navbar .toggle-btn { font-size: 18px; color: #333; cursor: pointer; }
        .user-profile { font-size: 12px; font-weight: 700; color: #333; text-transform: uppercase; cursor: pointer; }

        /* Dashboard Header */
        .page-title { font-size: 22px; font-weight: 700; color: #212529; margin-bottom: 20px; }
        
        /* Filter Card Box */
        .filter-section { max-width: 450px; margin-bottom: 40px; }
        .filter-label { font-size: 12px; font-weight: 600; color: #6c757d; min-width: 100px; }
        .form-select-custom { font-size: 12px; border-radius: 6px; border: 1px solid #ced4da; padding: 5px 12px; }

        /* Chart Section */
        .chart-container-box { position: relative; width: 220px; height: 220px; margin: 0 auto 15px auto; }
        .chart-percentage { position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); font-size: 28px; font-weight: 800; color: #2e7d32; }
        .chart-title { font-size: 11px; font-weight: 700; color: #2e7d32; text-align: center; margin-top: 10px; }
        .bottom-subtitle { text-align: center; font-size: 11px; font-weight: 700; color: #2e7d32; margin-top: 40px; }
    </style>
</head>
<body>

    <!-- Sidebar IPD System -->
    <div class="sidebar">
        <div>
            <div class="sidebar-brand">
                <span class="text-i">I</span><span class="text-p">P</span><span class="text-d">D</span>
            </div>
            <ul class="sidebar-menu">
                <li><a href="{{ url_for('home') }}" class="active"><i class="bi bi-house-door-fill"></i> HOME</a></li>
                <li><a href="#"><i class="bi bi-mortarboard-fill"></i> EKI</a></li>
                <li><a href="#"><i class="bi bi-file-earmark-text-fill"></i> ONE SHEET PROFILE</a></li>
                <li><a href="#"><i class="bi bi-display"></i> IDP</a></li>
                <li><a href="{{ url_for('dashboard') }}"><i class="bi bi-hdd-stack-fill"></i> INTEGRATED DATABASE TRAINING</a></li>
                <li><a href="#"><i class="bi bi-clock-history"></i> HISTORY</a></li>
                <li><a href="#"><i class="bi bi-plus-circle-fill"></i> MASTER & SET UP</a></li>
                <li><a href="{{ url_for('repository') }}"><i class="bi bi-folder-fill"></i> REPOSITORY (MASTER)</a></li>
                <li><a href="#"><i class="bi bi-calendar-event-fill"></i> COE</a></li>
                <li><a href="#"><i class="bi bi-archive-fill"></i> COMPETENCY DIRECTORY</a></li>
                <li><a href="#"><i class="bi bi-diagram-3-fill"></i> COMPETENCY MATRIX</a></li>
                <li><a href="#"><i class="bi bi-calculator-fill"></i> RESUME COE</a></li>
            </ul>
        </div>
        <div>
            <a href="{{ url_for('logout') }}" class="btn-logout-sidebar">
                <i class="bi bi-box-arrow-right"></i> Logout
            </a>
        </div>
    </div>

    <!-- Main Content Container -->
    <div class="main-container">
        
        <!-- Top Navbar -->
        <div class="top-navbar">
            <i class="bi bi-list toggle-btn"></i>
            <div class="user-profile">
                HAIKAL KENT <i class="bi bi-chevron-down ms-1"></i>
            </div>
        </div>

        <!-- Page Header -->
        <div class="page-title">Dashboard</div>

        <!-- Filter Options (Tahun & Jenis Training) -->
        <div class="filter-section">
            <div class="d-flex align-items-center mb-2">
                <div class="filter-label">Tahun</div>
                <select class="form-select form-select-custom">
                    <option value="2026" selected>2026</option>
                    <option value="2025">2025</option>
                </select>
            </div>
            <div class="d-flex align-items-center">
                <div class="filter-label">Jenis Training</div>
                <select class="form-select form-select-custom">
                    <option value="ATMP" selected>ATMP</option>
                    <option value="NON-ATMP">NON-ATMP</option>
                </select>
            </div>
        </div>

        <!-- 3 Donut Charts Section -->
        <div class="row text-center mt-4">
            <!-- Chart 1: 50% -->
            <div class="col-md-4 mb-4">
                <div class="chart-container-box">
                    <canvas id="chart1"></canvas>
                    <div class="chart-percentage">50%</div>
                </div>
                <div class="chart-title">Achievement KPP IDP Realization</div>
            </div>

            <!-- Chart 2: 85% -->
            <div class="col-md-4 mb-4">
                <div class="chart-container-box">
                    <canvas id="chart2"></canvas>
                    <div class="chart-percentage">85%</div>
                </div>
                <div class="chart-title">Achievement Dept. IDP Realization</div>
            </div>

            <!-- Chart 3: 100% -->
            <div class="col-md-4 mb-4">
                <div class="chart-container-box">
                    <canvas id="chart3"></canvas>
                    <div class="chart-percentage" style="font-size: 24px;">100%</div>
                </div>
                <div class="chart-title">Achievement My IDP Realization</div>
            </div>
        </div>

        <!-- Subtitle Keterangan Bawah -->
        <div class="bottom-subtitle">Achievement Kelulusan KPP IDP</div>

    </div>

    <!-- Script Chart.js Hijau KPP Mining -->
    <script>
        const createDoughnut = (canvasId, percentage) => {
            const ctx = document.getElementById(canvasId).getContext('2d');
            new Chart(ctx, {
                type: 'doughnut',
                data: {
                    datasets: [{
                        data: [percentage, 100 - percentage],
                        backgroundColor: ['#2e7d32', '#cccccc'],
                        borderWidth: 0
                    }]
                },
                options: {
                    cutout: '72%',
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        tooltip: { enabled: false },
                        legend: { display: false }
                    }
                }
            });
        };

        // Inisialisasi 3 Grafik Donut (50%, 85%, 100%)
        createDoughnut('chart1', 50);
        createDoughnut('chart2', 85);
        createDoughnut('chart3', 100);
    </script>
</body>
</html>
