// document.addEventListener('DOMContentLoaded', () => {
//   const app = document.getElementById('app') || document.body;

//   const books = [
//     { id: 101, title: 'Clean Code', author: 'Robert C. Martin', category: 'Programming', status: 'Available', shelf: 'A-12', issuedTo: '—' },
//     { id: 102, title: 'The Pragmatic Programmer', author: 'Andrew Hunt', category: 'Technology', status: 'Borrowed', shelf: 'B-04', issuedTo: 'Alice' },
//     { id: 103, title: 'Atomic Habits', author: 'James Clear', category: 'Self Improvement', status: 'Available', shelf: 'C-08', issuedTo: '—' },
//     { id: 104, title: 'Deep Work', author: 'Cal Newport', category: 'Productivity', status: 'Reserved', shelf: 'D-02', issuedTo: 'Bob' },
//     { id: 105, title: 'The Alchemist', author: 'Paulo Coelho', category: 'Fiction', status: 'Available', shelf: 'E-05', issuedTo: '—' },
//     { id: 106, title: 'Sapiens', author: 'Yuval Noah Harari', category: 'History', status: 'Borrowed', shelf: 'F-11', issuedTo: 'Chloe' }
//   ];

//   const members = [
//     { name: 'Alice Johnson', active: true, loans: 2 },
//     { name: 'Bob Smith', active: true, loans: 1 },
//     { name: 'Chloe Brown', active: false, loans: 0 },
//     { name: 'Daniel Lee', active: true, loans: 3 }
//   ];

//   const recentActivities = [
//     { title: 'Book issued', details: 'Clean Code → Alice Johnson', time: '08:40 AM' },
//     { title: 'Membership renewal', details: 'Bob Smith renewed for 6 months', time: '09:15 AM' },
//     { title: 'Book returned', details: 'The Alchemist was returned', time: '11:00 AM' },
//     { title: 'Overdue alert', details: '2 titles require follow-up', time: '01:20 PM' }
//   ];

//   const basePage = document.createElement('div');
//   basePage.className = 'library-app';

//   const shell = `
//     <aside class="sidebar">
//       <div class="brand">
//         <div class="brand-mark">L</div>
//         <div>
//           <h1>Library</h1>
//           <p>Management</p>
//         </div>
//       </div>

//       <nav class="nav">
//         <button class="nav-item active" type="button">Dashboard</button>
//         <button class="nav-item" type="button">Catalog</button>
//         <button class="nav-item" type="button">Members</button>
//         <button class="nav-item" type="button">Loans</button>
//         <button class="nav-item" type="button">Reports</button>
//         <button class="nav-item" type="button">Settings</button>
//       </nav>

//       <div class="sidebar-card">
//         <span class="mini-label">Quick stats</span>
//         <strong>128</strong>
//         <small>Books in stock</small>
//       </div>
//     </aside>

//     <main class="main-panel">
//       <header class="topbar">
//         <div>
//           <p class="eyebrow">Overview</p>
//           <h2>Library Dashboard</h2>
//         </div>

//         <div class="topbar-actions">
//           <label class="search-box" aria-label="Search books">
//             <span>🔎</span>
//             <input id="book-search" type="search" placeholder="Search books, authors..." />
//           </label>
//           <button class="primary-btn" type="button">+ Add Book</button>
//         </div>
//       </header>

//       <section class="stats-grid">
//         <article class="stat-card accent-blue">
//           <span>Total Books</span>
//           <strong id="total-books">0</strong>
//           <small>+12 this month</small>
//         </article>
//         <article class="stat-card accent-green">
//           <span>Active Members</span>
//           <strong id="active-members">0</strong>
//           <small>+8 this week</small>
//         </article>
//         <article class="stat-card accent-orange">
//           <span>Borrowed</span>
//           <strong id="borrowed-count">0</strong>
//           <small>6 overdue</small>
//         </article>
//         <article class="stat-card accent-red">
//           <span>Due Soon</span>
//           <strong id="due-soon">0</strong>
//           <small>2 need follow-up</small>
//         </article>
//       </section>

//       <section class="content-grid">
//         <div class="panel books-panel">
//           <div class="panel-header">
//             <h3>Books</h3>
//             <button type="button" class="ghost-btn">View all</button>
//           </div>

//           <div class="table-wrap">
//             <table>
//               <thead>
//                 <tr>
//                   <th>Title</th>
//                   <th>Author</th>
//                   <th>Category</th>
//                   <th>Status</th>
//                   <th>Shelf</th>
//                 </tr>
//               </thead>
//               <tbody id="books-table-body"></tbody>
//             </table>
//           </div>
//         </div>

//         <div class="panel side-panel">
//           <div class="panel-header">
//             <h3>Members</h3>
//             <button type="button" class="ghost-btn">Manage</button>
//           </div>
//           <ul id="members-list" class="member-list"></ul>

//           <div class="divider"></div>

//           <div class="panel-header compact-header">
//             <h3>Recent Activity</h3>
//           </div>
//           <ul id="activity-list" class="activity-list"></ul>
//         </div>
//       </section>
//     </main>
//   `;

//   basePage.innerHTML = shell;
//   app.appendChild(basePage);

//   const renderStats = () => {
//     document.getElementById('total-books').textContent = books.length;
//     document.getElementById('active-members').textContent = members.filter(member => member.active).length;
//     document.getElementById('borrowed-count').textContent = books.filter(book => book.status === 'Borrowed').length;
//     document.getElementById('due-soon').textContent = books.filter(book => book.status === 'Reserved').length;
//   };

//   const renderBooks = (items = books) => {
//     const tbody = document.getElementById('books-table-body');
//     tbody.innerHTML = items.map((book) => `
//       <tr>
//         <td>${book.title}</td>
//         <td>${book.author}</td>
//         <td>${book.category}</td>
//         <td><span class="status ${book.status.toLowerCase()}">${book.status}</span></td>
//         <td>${book.shelf}</td>
//       </tr>
//     `).join('');
//   };

//   const renderMembers = () => {
//     const list = document.getElementById('members-list');
//     list.innerHTML = members.map((member) => `
//       <li class="member-item">
//         <div class="profile-badge">${member.name.charAt(0)}</div>
//         <div>
//           <strong>${member.name}</strong>
//           <small>${member.active ? 'Active member' : 'Inactive'} · ${member.loans} loans</small>
//         </div>
//         <span class="tiny-pill ${member.active ? 'online' : 'offline'}">${member.active ? 'On' : 'Off'}</span>
//       </li>
//     `).join('');
//   };

//   const renderActivities = () => {
//     const list = document.getElementById('activity-list');
//     list.innerHTML = recentActivities.map((item) => `
//       <li>
//         <span class="dot"></span>
//         <div>
//           <strong>${item.title}</strong>
//           <small>${item.details}</small>
//         </div>
//         <time>${item.time}</time>
//       </li>
//     `).join('');
//   };

//   const handleSearch = (event) => {
//     const query = event.target.value.trim().toLowerCase();
//     if (!query) {
//       renderBooks();
//       return;
//     }

//     const filtered = books.filter((book) => {
//       const haystack = `${book.title} ${book.author} ${book.category}`.toLowerCase();
//       return haystack.includes(query);
//     });

//     renderBooks(filtered);
//   };

//   document.getElementById('book-search').addEventListener('input', handleSearch);

//   document.querySelectorAll('.nav-item').forEach((item) => {
//     item.addEventListener('click', () => {
//       document.querySelectorAll('.nav-item').forEach((btn) => btn.classList.remove('active'));
//       item.classList.add('active');
//     });
//   });

//   renderStats();
//   renderBooks();
//   renderMembers();
//   renderActivities();
// });
