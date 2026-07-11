import React from 'react';
import { Outlet } from 'react-router-dom';

const DashboardLayout = () => {
  return (
    <div className="min-h-screen bg-gray-50">
      <header className="bg-white shadow-md">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between h-16">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <img className="h-8 w-auto" src="https://dummyimage.com/120x30/000000/ffffff&text=School+Info" alt="School Information System" />
              </div>
              <div className="hidden md:block">
                <div className="ml-10 flex items-baseline space-x-4">
                  <a href="#" className="px-3 py-2 rounded-md text-sm font-medium text-gray-500 hover:text-gray-900 hover:bg-gray-50">Dashboard</a>
                  <a href="#" className="px-3 py-2 rounded-md text-sm font-medium text-gray-500 hover:text-gray-900 hover:bg-gray-50">Students</a>
                  <a href="#" className="px-3 py-2 rounded-md text-sm font-medium text-gray-500 hover:text-gray-900 hover:bg-gray-50">Attendance</a>
                  <a href="#" className="px-3 py-2 rounded-md text-sm font-medium text-gray-500 hover:text-gray-900 hover:bg-gray-50">Fees</a>
                  <a href="#" className="px-3 py-2 rounded-md text-sm font-medium text-gray-500 hover:text-gray-900 hover:bg-gray-50">Reports</a>
                </div>
              </div>
            </div>
            <div className="flex items-center">
              <div className="relative">
                <div className="absolute inset-y-0 left-0 flex items-center pl-3 pointer-events-none">
                  <svg className="h-5 w-5 text-gray-400" viewBox="0 0 20 20" fill="currentColor">
                    <path fillRule="evenodd" d="M8 4a4 4 0 100 8 4 4 0 000-8zM2 8a6 6 0 1110.89 3.476l1.178-1.155a1 1 0 00-1.294-1.632l-2.772-1.946a1 1 0 00-1.418 0l-2.772 1.946a1 1 0 00-1.294 1.632L2 18.476A6 6 0 012 8z" clipRule="evenodd" />
                  </svg>
                </div>
                <input type="text" className="block w-full pl-10 pr-4 sm:text-sm rounded-md border-gray-300 rounded-md shadow-sm placeholder-gray-400 focus:outline-none focus:ring-indigo-500 focus:border-indigo-500 sm:text-sm" placeholder="Search..." />
              </div>
              <div className="ml-4 flex items-center md:ml-6">
                <button type="button" className="bg-white rounded-md p-1 text-indigo-600 hover:bg-gray-100">
                  <span className="sr-only">View notifications</span>
                  <svg className="h-5 w-5" stroke="currentColor" fill="none" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M15 17h5l-1.405-1.405A2.032 2.032 0 0118 14.158v-1.315A3.002 3.002 0 0019 11v-1c0-1.104-.896-2-2-2h-1.218a3.004 3.004 0 00-2.932 2.504l-.118.042M7.5 8h10l-1.405-1.405A2.032 2.032 0 0015.405 4H5.596a2.032 2.032 0 00-1.405 1.405L7.5 8z" />
                  </svg>
                </button>

                <div className="ml-3 relative">
                  <div className="absolute inset-y-0 left-0 w-3 bg-blue-500 rounded-l"></div>
                  <div className="flex items-center h-10 pl-3">
                    <span className="text-sm font-medium text-gray-900">John Doe</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </header>

      <main>
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <Outlet />
        </div>
      </main>
    </div>
  );
};

export default DashboardLayout;