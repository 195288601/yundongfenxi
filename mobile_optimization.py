"""
移动端优化模块
提供响应式设计、PWA支持、移动设备适配等功能
"""

import streamlit as st
import json
import base64
from pathlib import Path

class MobileOptimizer:
    def __init__(self):
        self.mobile_breakpoints = {
            'mobile': 768,
            'tablet': 1024,
            'desktop': 1200
        }
        
    def inject_mobile_css(self):
        """注入移动端CSS样式"""
        mobile_css = """
        <style>
        /* 移动端响应式设计 */
        @media (max-width: 768px) {
            .main .block-container {
                padding-top: 1rem;
                padding-left: 1rem;
                padding-right: 1rem;
                max-width: 100%;
            }
            
            .stSelectbox > div > div {
                font-size: 14px;
            }
            
            .stButton > button {
                width: 100%;
                margin-bottom: 0.5rem;
            }
            
            .stColumns > div {
                margin-bottom: 1rem;
            }
            
            .metric-container {
                background: white;
                padding: 1rem;
                border-radius: 8px;
                box-shadow: 0 2px 4px rgba(0,0,0,0.1);
                margin-bottom: 1rem;
            }
            
            .chart-container {
                height: 300px !important;
            }
            
            /* 隐藏侧边栏在移动端 */
            .css-1d391kg {
                display: none;
            }
            
            /* 调整标题大小 */
            h1 {
                font-size: 1.5rem !important;
            }
            
            h2 {
                font-size: 1.3rem !important;
            }
            
            h3 {
                font-size: 1.1rem !important;
            }
            
            /* 表格响应式 */
            .dataframe {
                font-size: 12px;
                overflow-x: auto;
            }
            
            /* 输入框优化 */
            .stNumberInput > div > div > input {
                font-size: 16px; /* 防止iOS缩放 */
            }
            
            .stTextInput > div > div > input {
                font-size: 16px;
            }
        }
        
        /* 平板端适配 */
        @media (min-width: 769px) and (max-width: 1024px) {
            .main .block-container {
                padding-left: 2rem;
                padding-right: 2rem;
            }
            
            .chart-container {
                height: 400px !important;
            }
        }
        
        /* 触摸友好的按钮 */
        .stButton > button {
            min-height: 44px;
            touch-action: manipulation;
        }
        
        /* 改善滚动性能 */
        .main {
            -webkit-overflow-scrolling: touch;
        }
        
        /* 加载动画 */
        .loading-spinner {
            display: inline-block;
            width: 20px;
            height: 20px;
            border: 3px solid #f3f3f3;
            border-top: 3px solid #3498db;
            border-radius: 50%;
            animation: spin 1s linear infinite;
        }
        
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        
        /* 优化图表在移动端的显示 */
        .js-plotly-plot {
            width: 100% !important;
        }
        
        /* 改善表单体验 */
        .stForm {
            background: white;
            padding: 1rem;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        
        /* 优化指标卡片 */
        .metric-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 1rem;
            border-radius: 8px;
            text-align: center;
            margin-bottom: 1rem;
        }
        
        .metric-value {
            font-size: 2rem;
            font-weight: bold;
            margin-bottom: 0.5rem;
        }
        
        .metric-label {
            font-size: 0.9rem;
            opacity: 0.9;
        }
        
        /* 暗色模式支持 */
        @media (prefers-color-scheme: dark) {
            .metric-container {
                background: #2d3748;
                color: white;
            }
            
            .stForm {
                background: #2d3748;
                color: white;
            }
        }
        </style>
        """
        
        st.markdown(mobile_css, unsafe_allow_html=True)
    
    def create_pwa_manifest(self):
        """创建PWA清单文件"""
        manifest = {
            "name": "智慧体育运动表现分析系统",
            "short_name": "运动分析",
            "description": "专业的运动表现分析和数据可视化平台",
            "start_url": "/",
            "display": "standalone",
            "background_color": "#ffffff",
            "theme_color": "#3498db",
            "orientation": "portrait-primary",
            "icons": [
                {
                    "src": "data:image/svg+xml;base64," + self._generate_app_icon(),
                    "sizes": "192x192",
                    "type": "image/svg+xml",
                    "purpose": "any maskable"
                },
                {
                    "src": "data:image/svg+xml;base64," + self._generate_app_icon(),
                    "sizes": "512x512",
                    "type": "image/svg+xml",
                    "purpose": "any maskable"
                }
            ],
            "categories": ["sports", "fitness", "analytics"],
            "lang": "zh-CN",
            "scope": "/",
            "prefer_related_applications": False
        }
        
        return json.dumps(manifest, ensure_ascii=False, indent=2)
    
    def inject_pwa_support(self):
        """注入PWA支持代码"""
        pwa_html = f"""
        <script>
        // PWA支持
        if ('serviceWorker' in navigator) {{
            window.addEventListener('load', function() {{
                navigator.serviceWorker.register('/sw.js')
                    .then(function(registration) {{
                        console.log('SW registered: ', registration);
                    }})
                    .catch(function(registrationError) {{
                        console.log('SW registration failed: ', registrationError);
                    }});
            }});
        }}
        
        // 添加到主屏幕提示
        let deferredPrompt;
        window.addEventListener('beforeinstallprompt', (e) => {{
            e.preventDefault();
            deferredPrompt = e;
            showInstallPromotion();
        }});
        
        function showInstallPromotion() {{
            const installBanner = document.createElement('div');
            installBanner.innerHTML = `
                <div style="position: fixed; top: 0; left: 0; right: 0; background: #3498db; color: white; padding: 10px; text-align: center; z-index: 1000;">
                    <span>安装应用到主屏幕以获得更好体验</span>
                    <button onclick="installApp()" style="margin-left: 10px; background: white; color: #3498db; border: none; padding: 5px 10px; border-radius: 4px;">安装</button>
                    <button onclick="dismissInstall()" style="margin-left: 5px; background: transparent; color: white; border: 1px solid white; padding: 5px 10px; border-radius: 4px;">稍后</button>
                </div>
            `;
            document.body.appendChild(installBanner);
        }}
        
        function installApp() {{
            if (deferredPrompt) {{
                deferredPrompt.prompt();
                deferredPrompt.userChoice.then((choiceResult) => {{
                    if (choiceResult.outcome === 'accepted') {{
                        console.log('User accepted the install prompt');
                    }}
                    deferredPrompt = null;
                    dismissInstall();
                }});
            }}
        }}
        
        function dismissInstall() {{
            const banner = document.querySelector('div[style*="position: fixed"]');
            if (banner) {{
                banner.remove();
            }}
        }}
        
        // 检测设备类型
        function detectDevice() {{
            const width = window.innerWidth;
            if (width <= 768) {{
                return 'mobile';
            }} else if (width <= 1024) {{
                return 'tablet';
            }} else {{
                return 'desktop';
            }}
        }}
        
        // 优化触摸事件
        document.addEventListener('touchstart', function() {{}}, {{passive: true}});
        document.addEventListener('touchmove', function() {{}}, {{passive: true}});
        
        // 防止双击缩放
        let lastTouchEnd = 0;
        document.addEventListener('touchend', function (event) {{
            const now = (new Date()).getTime();
            if (now - lastTouchEnd <= 300) {{
                event.preventDefault();
            }}
            lastTouchEnd = now;
        }}, false);
        
        // 网络状态检测
        function updateOnlineStatus() {{
            const status = navigator.onLine ? 'online' : 'offline';
            if (status === 'offline') {{
                showOfflineMessage();
            }} else {{
                hideOfflineMessage();
            }}
        }}
        
        function showOfflineMessage() {{
            const offlineMsg = document.createElement('div');
            offlineMsg.id = 'offline-message';
            offlineMsg.innerHTML = `
                <div style="position: fixed; bottom: 0; left: 0; right: 0; background: #e74c3c; color: white; padding: 10px; text-align: center; z-index: 1000;">
                    网络连接已断开，部分功能可能无法使用
                </div>
            `;
            document.body.appendChild(offlineMsg);
        }}
        
        function hideOfflineMessage() {{
            const offlineMsg = document.getElementById('offline-message');
            if (offlineMsg) {{
                offlineMsg.remove();
            }}
        }}
        
        window.addEventListener('online', updateOnlineStatus);
        window.addEventListener('offline', updateOnlineStatus);
        
        // 性能优化
        function optimizePerformance() {{
            // 图片懒加载
            const images = document.querySelectorAll('img[data-src]');
            const imageObserver = new IntersectionObserver((entries, observer) => {{
                entries.forEach(entry => {{
                    if (entry.isIntersecting) {{
                        const img = entry.target;
                        img.src = img.dataset.src;
                        img.classList.remove('lazy');
                        imageObserver.unobserve(img);
                    }}
                }});
            }});
            
            images.forEach(img => imageObserver.observe(img));
        }}
        
        // 页面加载完成后执行优化
        document.addEventListener('DOMContentLoaded', optimizePerformance);
        </script>
        
        <link rel="manifest" href="data:application/json;base64,{base64.b64encode(self.create_pwa_manifest().encode()).decode()}">
        <meta name="theme-color" content="#3498db">
        <meta name="apple-mobile-web-app-capable" content="yes">
        <meta name="apple-mobile-web-app-status-bar-style" content="default">
        <meta name="apple-mobile-web-app-title" content="运动分析">
        <link rel="apple-touch-icon" href="data:image/svg+xml;base64,{self._generate_app_icon()}">
        """
        
        st.markdown(pwa_html, unsafe_allow_html=True)
    
    def create_mobile_navigation(self):
        """创建移动端导航"""
        nav_html = """
        <style>
        .mobile-nav {
            position: fixed;
            bottom: 0;
            left: 0;
            right: 0;
            background: white;
            border-top: 1px solid #e0e0e0;
            display: flex;
            justify-content: space-around;
            padding: 10px 0;
            z-index: 1000;
            box-shadow: 0 -2px 10px rgba(0,0,0,0.1);
        }
        
        .nav-item {
            display: flex;
            flex-direction: column;
            align-items: center;
            text-decoration: none;
            color: #666;
            font-size: 12px;
            padding: 5px;
            border-radius: 8px;
            transition: all 0.3s ease;
        }
        
        .nav-item:hover, .nav-item.active {
            color: #3498db;
            background: #f8f9fa;
        }
        
        .nav-icon {
            font-size: 20px;
            margin-bottom: 4px;
        }
        
        @media (min-width: 769px) {
            .mobile-nav {
                display: none;
            }
        }
        
        /* 为底部导航留出空间 */
        @media (max-width: 768px) {
            .main {
                padding-bottom: 80px;
            }
        }
        </style>
        
        <div class="mobile-nav">
            <a href="#" class="nav-item" onclick="scrollToSection('overview')">
                <div class="nav-icon">📊</div>
                <div>概览</div>
            </a>
            <a href="#" class="nav-item" onclick="scrollToSection('analysis')">
                <div class="nav-icon">📈</div>
                <div>分析</div>
            </a>
            <a href="#" class="nav-item" onclick="scrollToSection('charts')">
                <div class="nav-icon">📉</div>
                <div>图表</div>
            </a>
            <a href="#" class="nav-item" onclick="scrollToSection('settings')">
                <div class="nav-icon">⚙️</div>
                <div>设置</div>
            </a>
        </div>
        
        <script>
        function scrollToSection(sectionId) {
            const element = document.getElementById(sectionId);
            if (element) {
                element.scrollIntoView({ behavior: 'smooth' });
            }
            
            // 更新活跃状态
            document.querySelectorAll('.nav-item').forEach(item => {
                item.classList.remove('active');
            });
            event.target.closest('.nav-item').classList.add('active');
        }
        </script>
        """
        
        st.markdown(nav_html, unsafe_allow_html=True)
    
    def create_responsive_layout(self, content_type='default'):
        """创建响应式布局"""
        if content_type == 'dashboard':
            # 仪表板布局
            col1, col2, col3 = st.columns([1, 2, 1])
            return col1, col2, col3
        
        elif content_type == 'analysis':
            # 分析页面布局
            if self._is_mobile():
                # 移动端单列布局
                return st.container()
            else:
                # 桌面端双列布局
                col1, col2 = st.columns([2, 1])
                return col1, col2
        
        elif content_type == 'comparison':
            # 对比页面布局
            if self._is_mobile():
                return st.container()
            else:
                col1, col2, col3 = st.columns(3)
                return col1, col2, col3
        
        else:
            # 默认布局
            return st.container()
    
    def create_mobile_metrics_card(self, title, value, delta=None, delta_color="normal"):
        """创建移动端指标卡片"""
        delta_html = ""
        if delta is not None:
            color = "#28a745" if delta_color == "normal" and delta > 0 else "#dc3545" if delta < 0 else "#6c757d"
            delta_html = f'<div style="font-size: 0.8rem; color: {color}; margin-top: 4px;">{"↑" if delta > 0 else "↓" if delta < 0 else "→"} {abs(delta):.1f}</div>'
        
        card_html = f"""
        <div class="metric-card">
            <div class="metric-value">{value}</div>
            <div class="metric-label">{title}</div>
            {delta_html}
        </div>
        """
        
        st.markdown(card_html, unsafe_allow_html=True)
    
    def create_mobile_chart_container(self, chart, height=300):
        """创建移动端图表容器"""
        container_html = f"""
        <div class="chart-container" style="height: {height}px; overflow: hidden;">
        """
        
        st.markdown(container_html, unsafe_allow_html=True)
        st.plotly_chart(chart, use_container_width=True, config={
            'displayModeBar': False,
            'staticPlot': False,
            'responsive': True
        })
        st.markdown("</div>", unsafe_allow_html=True)
    
    def create_mobile_data_table(self, df, max_rows=10):
        """创建移动端数据表格"""
        if self._is_mobile():
            # 移动端显示简化表格
            if len(df) > max_rows:
                st.write(f"显示前{max_rows}行，共{len(df)}行数据")
                df_display = df.head(max_rows)
            else:
                df_display = df
            
            # 只显示重要列
            important_cols = []
            for col in df.columns:
                if any(keyword in col.lower() for keyword in ['速度', '心率', '功率', 'speed', 'hr', 'power']):
                    important_cols.append(col)
            
            if important_cols:
                df_display = df_display[important_cols]
            
            st.dataframe(df_display, use_container_width=True)
        else:
            # 桌面端显示完整表格
            st.dataframe(df, use_container_width=True)
    
    def create_mobile_form(self, form_key):
        """创建移动端友好的表单"""
        with st.form(form_key, clear_on_submit=False):
            st.markdown('<div class="stForm">', unsafe_allow_html=True)
            yield
            st.markdown('</div>', unsafe_allow_html=True)
    
    def add_loading_spinner(self, text="加载中..."):
        """添加加载动画"""
        spinner_html = f"""
        <div style="display: flex; align-items: center; justify-content: center; padding: 20px;">
            <div class="loading-spinner"></div>
            <span style="margin-left: 10px;">{text}</span>
        </div>
        """
        
        return st.markdown(spinner_html, unsafe_allow_html=True)
    
    def create_touch_friendly_buttons(self, buttons_config):
        """创建触摸友好的按钮组"""
        if self._is_mobile():
            # 移动端垂直排列
            for button_config in buttons_config:
                if st.button(
                    button_config['label'], 
                    key=button_config.get('key'),
                    help=button_config.get('help'),
                    use_container_width=True
                ):
                    return button_config['action']
        else:
            # 桌面端水平排列
            cols = st.columns(len(buttons_config))
            for i, button_config in enumerate(buttons_config):
                with cols[i]:
                    if st.button(
                        button_config['label'], 
                        key=button_config.get('key'),
                        help=button_config.get('help')
                    ):
                        return button_config['action']
        
        return None
    
    def optimize_chart_for_mobile(self, fig):
        """优化图表以适应移动端"""
        if self._is_mobile():
            # 移动端优化
            fig.update_layout(
                height=300,
                margin=dict(l=20, r=20, t=40, b=20),
                font=dict(size=10),
                showlegend=True,
                legend=dict(
                    orientation="h",
                    yanchor="bottom",
                    y=1.02,
                    xanchor="right",
                    x=1
                )
            )
            
            # 简化坐标轴标签
            fig.update_xaxes(tickangle=45)
            fig.update_yaxes(title_font_size=10)
            
        return fig
    
    def create_offline_support(self):
        """创建离线支持"""
        offline_js = """
        <script>
        // 缓存关键数据
        function cacheData(key, data) {
            try {
                localStorage.setItem(key, JSON.stringify(data));
            } catch (e) {
                console.warn('无法缓存数据:', e);
            }
        }
        
        function getCachedData(key) {
            try {
                const data = localStorage.getItem(key);
                return data ? JSON.parse(data) : null;
            } catch (e) {
                console.warn('无法读取缓存数据:', e);
                return null;
            }
        }
        
        // 检查网络状态
        function checkNetworkStatus() {
            return navigator.onLine;
        }
        
        // 离线时显示缓存数据
        function showOfflineData() {
            const cachedData = getCachedData('lastAnalysisData');
            if (cachedData) {
                // 显示缓存的分析数据
                console.log('显示离线缓存数据');
            }
        }
        
        // 网络恢复时同步数据
        window.addEventListener('online', function() {
            console.log('网络已恢复，开始同步数据');
            // 同步离线期间的数据
        });
        </script>
        """
        
        st.markdown(offline_js, unsafe_allow_html=True)
    
    def _generate_app_icon(self):
        """生成应用图标的SVG"""
        svg_icon = """
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 192 192">
            <defs>
                <linearGradient id="grad1" x1="0%" y1="0%" x2="100%" y2="100%">
                    <stop offset="0%" style="stop-color:#3498db;stop-opacity:1" />
                    <stop offset="100%" style="stop-color:#2980b9;stop-opacity:1" />
                </linearGradient>
            </defs>
            <rect width="192" height="192" rx="20" fill="url(#grad1)"/>
            <path d="M48 96 L96 48 L144 96 L96 144 Z" fill="white" opacity="0.9"/>
            <circle cx="96" cy="96" r="20" fill="white"/>
            <path d="M60 120 Q96 100 132 120" stroke="white" stroke-width="4" fill="none"/>
            <text x="96" y="160" text-anchor="middle" fill="white" font-family="Arial" font-size="16" font-weight="bold">运动分析</text>
        </svg>
        """
        
        return base64.b64encode(svg_icon.encode()).decode()
    
    def _is_mobile(self):
        """检测是否为移动端"""
        # 在Streamlit中，我们可以通过JavaScript检测，但这里使用简化方法
        # 实际应用中可以通过session state存储设备类型
        return st.session_state.get('is_mobile', False)
    
    def detect_device_type(self):
        """检测设备类型"""
        device_detection_js = """
        <script>
        function detectDeviceType() {
            const width = window.innerWidth;
            const userAgent = navigator.userAgent;
            
            let deviceType = 'desktop';
            let isMobile = false;
            
            if (width <= 768 || /Android|webOS|iPhone|iPad|iPod|BlackBerry|IEMobile|Opera Mini/i.test(userAgent)) {
                deviceType = 'mobile';
                isMobile = true;
            } else if (width <= 1024) {
                deviceType = 'tablet';
            }
            
            // 通过Streamlit的方式传递设备信息
            window.parent.postMessage({
                type: 'streamlit:setComponentValue',
                value: {
                    device_type: deviceType,
                    is_mobile: isMobile,
                    screen_width: width,
                    screen_height: window.innerHeight
                }
            }, '*');
        }
        
        // 页面加载时检测
        detectDeviceType();
        
        // 窗口大小改变时重新检测
        window.addEventListener('resize', detectDeviceType);
        </script>
        """
        
        st.markdown(device_detection_js, unsafe_allow_html=True)
    
    def create_service_worker(self):
        """创建Service Worker文件内容"""
        sw_content = """
const CACHE_NAME = 'sports-analysis-v1';
const urlsToCache = [
    '/',
    '/static/css/main.css',
    '/static/js/main.js'
];

self.addEventListener('install', function(event) {
    event.waitUntil(
        caches.open(CACHE_NAME)
            .then(function(cache) {
                return cache.addAll(urlsToCache);
            })
    );
});

self.addEventListener('fetch', function(event) {
    event.respondWith(
        caches.match(event.request)
            .then(function(response) {
                if (response) {
                    return response;
                }
                return fetch(event.request);
            }
        )
    );
});

// 后台同步
self.addEventListener('sync', function(event) {
    if (event.tag === 'background-sync') {
        event.waitUntil(doBackgroundSync());
    }
});

function doBackgroundSync() {
    // 同步离线数据
    return new Promise(function(resolve) {
        // 实现数据同步逻辑
        resolve();
    });
}
"""
        return sw_content
    
    def apply_mobile_optimizations(self):
        """应用所有移动端优化"""
        # 注入CSS样式
        self.inject_mobile_css()
        
        # 添加PWA支持
        self.inject_pwa_support()
        
        # 检测设备类型
        self.detect_device_type()
        
        # 创建移动端导航
        self.create_mobile_navigation()
        
        # 添加离线支持
        self.create_offline_support()
        
        # 添加视口元标签
        viewport_meta = """
        <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
        """
        st.markdown(viewport_meta, unsafe_allow_html=True)