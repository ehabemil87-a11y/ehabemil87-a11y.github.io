# All site text lives here. Edit this file, then run: python3 _build/build.py

SITE = dict(
    name="Ehab Ayad",
    title="Business & Systems Analyst",
    location="Riyadh, Saudi Arabia",
    phone="+966 55 181 9869",
    phone_link="+966551819869",
    email="ehab.emil87@gmail.com",
    linkedin="https://www.linkedin.com/in/ehab-ayad",
    cv="Ehab_Ayad_Resume.pdf",
    lead="Hi, I'm Ehab — a business and systems analyst with 17+ years across industrial, retail, and service sectors in Egypt and Saudi Arabia.",
    intro=[
        "My strength is practical know-how: I spot what can be improved, propose the development, and design exactly how to implement it, then put it into practice. "
        "I help management decide with KPI dashboards and reports, and I build internal systems, from Excel VBA tools to full web apps "
        "with databases and approval workflows, that make information easier to reach, faster, and more accurate. Behind that is hands-on "
        "administrative experience at every level, from data entry up to supporting General Managers and business owners.",
    ],
    years="17+",
)

PILLARS = [
    ("Business analysis", "Decisions backed by data",
     "KPI dashboards, management reports, and cost and performance analysis that guide senior management: revenue dashboards for 13 branches and analysis behind 3M EGP in annual savings.",
     ["Excel & Power BI dashboards", "KPI development", "Cost & performance analysis"]),
    ("Systems analysis", "Systems that make information faster and more accurate",
     "From requirements and workflow design to working systems: Excel VBA tools and full-stack web apps with databases, multi-stage approvals, and audit logs that replace paper and spreadsheets.",
     ["Requirements & process gaps", "Workflow automation", "SQL / PostgreSQL web apps"]),
    ("Administration", "Experience at every level, up to senior management",
     "Hands-on administration from data entry and office operations to executive support for General Managers and business owners, so the systems I build fit how offices really work.",
     ["Executive support", "HR & documentation", "Meetings & correspondence"]),
]

STATS = [
    ("17+", "years across industrial, retail and service sectors"),
    ("3,000+", "records managed in the portal I built for Aldeyabi Group"),
    ("13", "branches running my dashboards and systems at Wadi Degla"),
    ("3M EGP", "annual cost savings from performance analysis (≈ 20%)"),
]

SKILLS = [
    ("Business analysis & decision support", [
        "Business & data analysis · KPI development", "Dashboard design & management reporting", "Cost & performance analysis",
        "Data modeling, cleaning & visualization", "Executive presentations & briefings"]),
    ("Systems analysis & development", [
        "Requirements analysis & process gap identification", "Process & procedure design · workflow automation", "Database design (SQL / PostgreSQL)",
        "Approval workflows, access control & audit trails", "Excel VBA · Power BI (DAX) · HTML / JavaScript · SAP & SAP C4C"]),
    ("Administration & executive operations", [
        "Executive support & office management", "Calendar, meeting & VIP logistics", "Confidential correspondence & reporting",
        "HR administration & documentation control", "Procurement, inventory & budget monitoring"]),
]

EXPERIENCE = [
    ("Executive Assistant", "Aldeyabi Group", "Riyadh, Saudi Arabia", "Jun 2026 – Present", [
        "Independently designed and built a full-stack support-services portal (HTML/JS + Supabase/PostgreSQL) with 15+ modules, multi-stage and email quick-approvals, and a full audit log, managing 3,000+ records.",
        "Prepare management reports, briefings, and data analysis that support senior management decisions.",
        "Support system implementation: analyze requirements, identify process gaps, and coordinate with system providers.",
        "Direct executive support to the Owner & General Manager: calendar, meetings, correspondence, and follow-up on decisions."]),
    ("Operations Manager", "Beit Aziz for Furniture", "Cairo, Egypt", "Aug 2025 – May 2026", [
        "Designed and deployed an integrated Excel VBA system covering the full client journey, from inspection and contract through manufacturing to delivery, with payment tracking and automated PDF documentation.",
        "Implemented reporting tools and structured workflows that improved accuracy by 25% and reduced manual workload by 25%.",
        "Developed executive KPI and revenue dashboards to support strategic decision-making.",
        "Led daily operations across 3 branches and the factory (30 staff), reporting directly to the owner."]),
    ("Business Analyst", "Wadi Degla Holding", "Cairo, Egypt", "Jan 2024 – Jul 2025", [
        "Designed and deployed the Membership Office Operations System (Excel VBA) and executive revenue dashboards (Excel & Power BI) across 13 branches, supporting 25% revenue growth.",
        "Designed and built a full-stack HR workflow & approval system replacing paper-based processes.",
        "Automated business and operational reports, saving 8+ hours weekly and increasing data reliability by 90%.",
        "Conducted cost and performance analysis that reduced annual expenses by 3M EGP (≈ 20%)."]),
    ("Executive, Administrative & Operations Coordinator", "Wadi Degla Holding", "Cairo, Egypt", "Jan 2023 – Dec 2023", [
        "Compiled and analyzed confidential monthly reports for the GM, improving reporting efficiency by 30% via automated Excel templates.",
        "Streamlined administrative workflows, reducing operational costs by 25%.",
        "Managed complex calendars and coordinated 20+ high-level meetings monthly with zero scheduling conflicts; mentored 12 interns into full-time roles."]),
    ("Administrative & Operations Specialist", "Wadi Degla Holding", "Cairo, Egypt", "Jan 2021 – Dec 2022", [
        "Digitized HR and documentation processes, improving accuracy by up to 90%.",
        "Prepared HR, payroll, and KPI/financial performance reports supporting management planning."]),
    ("Administrative Assistant", "Wadi Degla Holding", "Cairo, Egypt", "Jan 2019 – Dec 2020", [
        "Oversaw office supplies and inventory, improving stock accuracy to 95% and reducing over-ordering by 25%.",
        "Managed onboarding for 150+ employees and resolved 200+ inquiries monthly."]),
    ("Administrative Secretary", "Wadi Degla Holding", "Cairo, Egypt", "Jan 2017 – Dec 2018", [
        "Managed scheduling, executive correspondence, meeting coordination, and recruitment logistics for 60+ candidates."]),
    ("Operations Analyst (part-time)", "El Massa Language School", "Cairo, Egypt", "Jan 2016 – Sep 2024", [
        "Automated reporting and administrative workflows, saving 10+ hours monthly.",
        "Implemented digital filing systems, reducing paper usage by 50%.",
        "Provided timely performance reports supporting strategic decision-making."]),
    ("Customer Service Representative", "Wadi Degla Holding", "Egypt", "Jan 2015 – Dec 2016", [
        "Handled member inquiries and onboarding, contributing to a 20% improvement in customer satisfaction scores."]),
    ("Data Entry Clerk", "Wadi Degla Holding", "Cairo, Egypt", "Jan 2013 – Dec 2014", [
        "Maintained and verified large datasets, reducing errors by 30%.",
        "Processed daily transactions and ensured accurate documentation supporting business operations."]),
    ("Administrative Analyst", "Orange Egypt", "Cairo, Egypt", "Jan 2010 – Dec 2012", [
        "Analyzed 6M+ customer records to optimize operational workflows and improve service quality.",
        "Reduced complaint escalation by 40% through process improvements."]),
    ("Earlier roles", "Hilton Sharm Dreams Resort · Alico Insurance", "Egypt", "2009", [
        "Customer service and administrative support."]),
]

EDUCATION = [
    "Bachelor of Management Information Systems — New Cairo Academy, Egypt (2005 – 2009)",
]

# Almentor certificates (sponsored by Wadi Degla Holding), most relevant first: (course, date)
CERTS = [
    ("Creating & Managing Interactive Dashboards using Excel", "Oct 2024"),
    ("Professional Business Writing", "Sep 2024"),
    ("Secrets of Developing Effective Influencing Habits", "Sep 2024"),
    ("Mastering Effective Communication Skills", "Sep 2024"),
    ("Stress Management", "Sep 2024"),
]

# Each project: slug, short title, kind, card text, meta, sections, gallery [(image, caption title, caption text)]
PROJECTS = [
 dict(
  slug="aldeyabi-portal", n=1, title="Aldeyabi Support Services Portal", kind="Web App",
  thumb="home_02", company="Aldeyabi Group, Riyadh", year="2026",
  role="Executive Assistant — independently designed and built the portal (business analysis, design & development)",
  tools=["HTML", "JavaScript", "Supabase (PostgreSQL)", "GitHub Pages"],
  card="A full-stack internal platform with 15+ modules managing 3,000+ operational records: multi-stage approvals, compliance dashboards, automated PDF archiving, and a full audit log.",
  overview=[
   "A full-stack internal web platform I designed and built from scratch for Aldeyabi Group. It replaced paper-based and spreadsheet-driven processes with a single Arabic (RTL) portal covering HR requests, multi-stage approvals, procurement, expenses, contractor progress billing, government relations, contracts, fleet, and documentation. All modules run on one secured database with role-based access and a full audit trail.",
   "Today the portal manages 870+ employee contracts, 150+ vehicles and 30+ drivers, 1,400+ government-relations records, 160 statutory certificates across 8 group companies, 130+ contractor progress claims, 100+ utility bill schedules, and 35 lease contracts."],
  objective="Digitize the group's support-services operations end to end, so every request is submitted, routed, approved, archived, and traceable in one place, while giving management real-time visibility over pending approvals and upcoming expiries.",
  contributions=[
   "Gathered requirements from HR, finance, government relations, and management, and translated them into workflows and a data model.",
   "Designed a PostgreSQL (Supabase) back-end with secured server-side functions, token-based sessions, and granular per-module permissions.",
   "Built a configurable multi-stage approval engine (approve / return / reject with mandatory notes, resubmission, and stage routing).",
   "Implemented one-click email approvals through secure, time-limited action links.",
   "Automated PDF generation of fully approved requests, archived directly to the employee's file.",
   "Built a 360° Employee File that consolidates profile, contract, request history, and attachments, with one-click ZIP download.",
   "Created expiry-tracking modules (Iqama, statutory certificates, employee and lease contracts, vehicles) with dashboards and alerts.",
   "Developed a system-wide Audit Log showing who changed what and when, with old vs. new values."],
  results=[
   "Brought about 3,000 operational records, previously spread across spreadsheets and paper files, into one secured, searchable system.",
   "Replaced manual, paper-based approval cycles with a trackable digital workflow.",
   "Gave management instant visibility over pending requests and upcoming expiries.",
   "Strengthened compliance and accountability through a complete audit trail and centralized document archive.",
   "Reduced follow-up effort, since approvers can act directly from email on any device."],
  highlights=["15+ integrated modules", "Multi-stage approvals with email quick-actions", "Role-based access & full audit log",
              "Automated PDF archiving", "Expiry & compliance alerts", "360° Employee File"],
  note="Sensitive data in all screenshots has been blurred for confidentiality.",
  gallery=[
   ("p1_01", "Portal home — support services hub", "The central entry point, giving each user role-based access to all support-services modules, with live headline statistics across fleet, drivers, certificates, and utility bills. Each module card shows its current status at a glance."),
   ("p1_02", "HR request — multi-stage approval workflow", "Every HR request (leave, resignation, clearance, work commencement) follows an approval chain based on the employee's department and branch. Each stage records the approver, timestamp, and notes; once fully approved, the request is saved as a PDF to the employee's file with one click."),
   ("p1_03", "Employee contracts — status & expiry tracking", "A consolidated register of all employee contracts across the group, broken down by status and by days remaining until expiry. Every indicator filters the table instantly, with Excel import/export and on-demand expiry alerts."),
   ("p1_04", "Government relations dashboard", "Monitors Iqama, medical insurance, exit/re-entry visas, and traffic violations across all registered workers, with the most urgent expiries first. It turned a scattered, spreadsheet-based follow-up into one prioritized action list."),
   ("p1_05", "Fleet & drivers dashboard", "Tracks every vehicle's registration, periodic inspection, insurance, and operating card, alongside driver licenses and permits. Compliance rates give management an instant view of fleet readiness."),
   ("p1_06", "Statutory certificates — expiry monitoring", "Tracks Commercial Registration, Zakat, GOSI, Chamber of Commerce and other certificates for all group companies, by expiry window, preventing penalties from missed deadlines."),
   ("p1_07", "Progress billing — stage tracking & analytics", "Follows every contractor progress claim from submission through internal approval and external platform stages until collection. Analytics by stage and client show exactly where claims are waiting."),
   ("p1_08", "Expense requests — bottleneck tracking", "Answers a key management question: who is the request waiting on, and for how long? Pending requests are grouped by approver and sorted by waiting time."),
   ("p1_09", "Documentation center — automatic PDF archiving", "Approved HR requests are converted to PDF and archived in the employee's folder, tagged with the request number and approval details, replacing manual printing and filing."),
   ("p1_10", "Audit log — full change history", "Every create, update, and delete is logged with the user, timestamp, and field-level old vs. new values, supporting compliance and internal audit reviews."),
  ]),
 dict(
  slug="sales-operations-system", n=2, title="Integrated Sales, Operations & Client Management System", kind="Excel VBA",
  thumb="home_03", company="Beit Aziz for Furniture, Cairo", year="2025 – 2026",
  role="Operations Manager, Designer & Developer",
  tools=["Excel", "VBA", "Pivot Tables", "Slicers", "Dashboards"],
  card="An Excel VBA system covering the full client journey, from inspection and contract through manufacturing to delivery, with live payment tracking and automated PDF documentation. Improved accuracy and cut manual workload by 25% each.",
  overview=["An advanced Excel VBA system that digitizes the full operational lifecycle, from showroom visits and client acquisition through manufacturing to delivery and performance analysis. Built across 19 integrated worksheets with 14 pivot reports and 11 charts, it consolidates scattered data into automated dashboards and reports."],
  objective="Centralize sales and operational workflows to enable real-time tracking of clients, revenue, payments, deliveries, and performance.",
  contributions=[
   "Designed a centralized data structure integrating sales, clients, payments, and deliveries.",
   "Built a main control panel for fast navigation across modules.",
   "Automated client journey tracking from inspection to delivery.",
   "Developed dashboards and pivot-based reports for revenue, payments, and item-level analysis.",
   "Created delivery scheduling aligned with contract dates to optimize capacity.",
   "Implemented integrated documentation with automated PDF generation.",
   "Automated navigation, search, and document generation with VBA, so non-technical staff operate the system without touching the underlying sheets.",
   "Built showroom visit tracking and inspection/meeting reservations, with printable deal and inspection forms."],
  results=[
   "Improved data accuracy by 25% and reduced manual workload by 25% through structured workflows and automated reporting.",
   "Eliminated manual follow-ups and reduced errors across sales, factory, and delivery teams.",
   "Accelerated payment tracking and revenue reporting.",
   "Enabled management to prevent overbooking and monitor delivery capacity.",
   "Supported cost optimization, delivery planning, and sales performance decisions."],
  highlights=["19 integrated worksheets", "14 pivot reports · 11 charts", "Automated client journey tracking", "Real-time payment visibility",
              "Delivery scheduling by contract", "Integrated PDF documentation"],
  gallery=[
   ("p2_01", "Home page — main control panel", "The command center of the system: one structured navigation interface to every module, so non-technical users move between client data, dashboards, reports, inspections, and documentation without manual sheet navigation."),
   ("p2_02", "Client dashboard — dynamic search (empty state)", "Before a client is selected, a search-as-you-type box suggests matching client names, speeding access and reducing data entry errors even with large datasets."),
   ("p2_03", "Client dashboard — full overview & documents", "After selecting a client, one view shows contract details, payment progress, remaining balance, delivery schedule, and current stage, with a process tracker from inspection to delivery and direct access to the client's PDF archive."),
   ("p2_04", "Item sales & performance analysis", "An item-level view of best-selling and most profitable products, pricing effectiveness, and revenue contribution, with slicers and dynamic charts for fast drill-down."),
  ]),
 dict(
  slug="membership-office-system", n=3, title="Membership Office Operations System", kind="Excel VBA",
  thumb="home_05", company="Wadi Degla Holding, Cairo", year="2024 – 2025",
  role="Business Analyst, Designer & Developer",
  tools=["Excel", "VBA", "Advanced Formulas"],
  card="An all-in-one Excel VBA system running the entire membership office: renewals, joinings, separations, freezes, upgrades, offers, bank installments, and request forms. Rolled out across 13 branches, supporting 25% revenue growth.",
  overview=["An all-in-one Excel VBA system that runs the daily operation of the membership affairs office. It covers every member transaction (renewals, joinings, separations, freezes, and upgrades) across two membership packages (Normal and Smart), with automatic fee, penalty, and discount calculations based on pricing policies. It consolidates more than 100 worksheets into one menu-driven tool, replacing manual calculations and scattered reference files."],
  objective="Give membership office staff one reliable tool to calculate any member transaction instantly and accurately, apply the correct pricing policy every time, and reach every procedure, required document, and request form from one place.",
  contributions=[
   "Designed a menu-driven interface with VBA navigation across 100+ worksheets, so staff reach any procedure in a few clicks.",
   "Built automatic fee and penalty calculators for annual renewals based on family composition and renewal year, with deductions for canceled members.",
   "Developed calculators for every joining scenario: spouse, second spouse, children, stepchildren as affiliates, first and second affiliates, and nannies.",
   "Automated separation calculations (with and without contract, divorced memberships, children's separation), plus freezes and package upgrades.",
   "Created a bank installment calculator covering multiple banks and payment providers, with interest and remaining-balance calculations.",
   "Built an employee membership module covering eligibility, special pricing, installment plans, and remaining installments.",
   "Added seasonal offer calculators (Black Friday, Mother's Day, Father's Day, new membership offers).",
   "Standardized member request forms with filling instructions, and centralized required documents, FAQs, card delivery locations, and lost & found."],
  results=[
   "Eliminated manual calculation errors by applying pricing policies automatically.",
   "Accelerated member service, since any transaction is calculated instantly at the desk.",
   "Standardized procedures and forms across the office, reducing dependency on individual experience.",
   "Rolled out across 13 branches and, together with the executive revenue dashboards, supported 25% revenue growth."],
  highlights=["100+ worksheets in one menu-driven system", "Normal & Smart packages", "Automatic renewal, penalty & separation calculations",
              "Bank installment calculator", "Employee memberships", "Standardized request forms"],
  gallery=[
   ("p3_01", "Main menu — membership office control panel", "One-click access to every procedure: renewals, joinings, separations, freezes, upgrades, offers, installments, employee memberships, and request forms, with back-navigation on every sheet."),
   ("p3_02", "Annual renewal — initial state", "The renewal calculator before any input, laid out for the main member, spouses, children, and affiliates across renewal years. Staff only select the year and enter family details."),
   ("p3_03", "Annual renewal — calculation in action", "Once family members and years are entered, the system calculates renewal fees, late penalties, and deductions for canceled members by pricing policy, and the total updates instantly."),
  ]),
 dict(
  slug="revenue-dashboard-power-bi", n=4, title="Membership Revenue & Target Dashboard", kind="Power BI",
  thumb="home_04", company="Wadi Degla Holding, Cairo", year="2024 – 2025",
  role="Business Analyst",
  tools=["Power BI", "DAX", "Data Modeling"],
  card="8 interactive report pages built with DAX and data modeling, analyzing revenue across clubs, sectors, months, and income streams against targets, including peak vs. low demand periods and color-coded target status. Deployed across 13 branches.",
  overview=["An interactive Power BI dashboard of 8 report pages that gives management one view of membership revenue across 13 branches: total revenue against target, performance by club and sector, monthly workload, peak and low demand periods, and color-coded target status. It is the Power BI version of the Excel revenue dashboard (Project 5)."],
  objective="Give management a live, filterable view of revenue and target achievement by club, sector, month, and income stream, so underperforming clubs and months are spotted early.",
  contributions=[
   "Designed 8 interactive report pages with page navigation and slicers for date, club, and section.",
   "Built the data model and DAX measures for revenue, target, achievement percentage, and over/under target.",
   "Combined data from multiple sources into one model for dynamic analysis.",
   "Built visuals for club revenue vs. target, each club's contribution to the overall target, monthly workload, and peak vs. low demand periods.",
   "Added a color-coded target status table: green for clubs that met target, red for those that fell short."],
  results=[
   "Enabled faster decision-making based on accurate, live data.",
   "Improved management visibility into underperforming clubs and months.",
   "Supported staff allocation and promotional planning through peak vs. low demand analysis.",
   "Deployed across 13 branches, giving management a unified view of revenue, targets, and peak periods."],
  highlights=["8 interactive report pages", "DAX measures & data model", "Slicers by date, club & section", "Peak vs. low demand analysis",
              "Color-coded target status", "13 branches"],
  gallery=[
   ("p4_01", "Overall dashboard summary", "Total revenue, overall target, and achievement percentage, with key charts showing the performance of each income stream."),
   ("p4_02", "Club revenue vs. individual target", "Compares each club's actual revenue with its assigned target, showing over- and underperforming clubs at a glance."),
   ("p4_03", "Club contribution to the organizational target", "The share of the overall company target achieved by each club and section, showing where improvement is needed."),
   ("p4_04", "Club monthly performance & workload", "Each club's achievement month by month, highlighting the months with higher and lower workloads."),
   ("p4_05", "Peak vs. low demand periods", "The busiest and slowest times of the year, helping managers plan staff allocation and promotional campaigns."),
   ("p4_06", "Target achievement status — color-coded table", "Clubs that met their targets in green and those that fell short in red, for fast decision-making."),
   ("p4_07", "Overall revenue by club & income stream", "Total revenue generated by each club across all income streams, for a wide comparison of clubs and income sources."),
  ]),
 dict(
  slug="revenue-dashboard-excel", n=5, title="Membership Revenue & Target Dashboard", kind="Excel",
  thumb="home_06", company="Wadi Degla Holding, Cairo", year="2024", role="Business Analyst",
  tools=["Excel", "Pivot Tables", "Slicers", "Charts"],
  card="An Excel dashboard built on 35 pivot tables and 36 charts, analyzing revenue across 13 income streams by club, sector, and month against targets, plus card printing and delivery tracking. Deployed across 13 branches.",
  overview=["An Excel dashboard built on 35 pivot tables and 36 charts that analyzes membership revenue across 13 income streams by club, sector, and month against targets, together with card printing and delivery tracking. It gives management a detailed, filterable view of revenue and target fulfillment across 13 branches."],
  objective="Provide a detailed view of revenue and target achievement across sectors and clubs, so management can see strengths and weaknesses and act on them.",
  contributions=[
   "Built 35 pivot tables and 36 charts on a single data source.",
   "Analyzed revenue across 13 income streams by club, sector, and month against targets.",
   "Added slicers to compare sectors (for example, Maadi vs. East Cairo), clubs, and months instantly.",
   "Tracked each club's target fulfillment and its contribution to the overall target.",
   "Added card printing and delivery tracking."],
  results=[
   "Identified clubs needing additional support.",
   "Pinpointed the months that missed their targets.",
   "Deployed across 13 branches, giving management a unified view of revenue, targets, and peak periods."],
  highlights=["35 pivot tables · 36 charts", "13 income streams", "Slicers by club, sector & month", "Card printing & delivery tracking", "13 branches"],
  gallery=[
   ("p5_01", "Overall performance summary", "Total revenue achieved, the overall target, and the percentage of target completion, with charts showing each income stream's contribution."),
   ("p5_02", "Sector comparison — Maadi vs. East Cairo", "With a sector filter applied, the dashboard compares two sectors directly, showing which performs better and where adjustments are needed."),
   ("p5_03", "Club revenue vs. target achievement", "Each club's actual revenue against its target percentage, for quick identification of high and low performers."),
   ("p5_04", "Club contribution to the overall target", "How much each club contributed to the total organizational target, showing which clubs lead and which need support."),
  ]),
]
