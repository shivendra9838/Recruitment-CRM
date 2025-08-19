import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import axios from 'axios';
import { 
  ArrowLeft, 
  Building2, 
  Users, 
  Briefcase, 
  UserCheck, 
  Activity,
  Phone,
  Mail,
  Plus,
  Edit,
  Calendar,
  MapPin,
  Globe,
  Tag
} from 'lucide-react';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const CompanyProfile = () => {
  const { companyId } = useParams();
  const navigate = useNavigate();
  const [activeTab, setActiveTab] = useState('overview');
  const [company, setCompany] = useState(null);
  const [summary, setSummary] = useState(null);
  const [contacts, setContacts] = useState([]);
  const [jobs, setJobs] = useState([]);
  const [candidates, setCandidates] = useState([]);
  const [activities, setActivities] = useState([]);
  const [loading, setLoading] = useState(true);
  
  // Quick action states
  const [showQuickAction, setShowQuickAction] = useState(false);
  const [quickActionType, setQuickActionType] = useState('');
  const [quickActionData, setQuickActionData] = useState({
    subject: '',
    description: '',
    contact_id: ''
  });

  useEffect(() => {
    fetchCompanyData();
  }, [companyId]);

  const fetchCompanyData = async () => {
    try {
      setLoading(true);
      
      // Fetch company summary (includes company details and stats)
      const summaryResponse = await axios.get(`${API}/companies/${companyId}/summary`);
      setSummary(summaryResponse.data);
      setCompany(summaryResponse.data.company);
      
      // Fetch detailed data based on active tab
      await Promise.all([
        fetchContacts(),
        fetchJobs(),
        fetchCandidates(),
        fetchActivities()
      ]);
    } catch (error) {
      console.error('Error fetching company data:', error);
    } finally {
      setLoading(false);
    }
  };

  const fetchContacts = async () => {
    try {
      const response = await axios.get(`${API}/contacts?company_id=${companyId}`);
      setContacts(response.data);
    } catch (error) {
      console.error('Error fetching contacts:', error);
    }
  };

  const fetchJobs = async () => {
    try {
      const response = await axios.get(`${API}/jobs?company_id=${companyId}`);
      setJobs(response.data);
    } catch (error) {
      console.error('Error fetching jobs:', error);
    }
  };

  const fetchCandidates = async () => {
    try {
      const response = await axios.get(`${API}/candidates?company_id=${companyId}`);
      setCandidates(response.data);
    } catch (error) {
      console.error('Error fetching candidates:', error);
    }
  };

  const fetchActivities = async () => {
    try {
      const response = await axios.get(`${API}/activities?company_id=${companyId}`);
      setActivities(response.data);
    } catch (error) {
      console.error('Error fetching activities:', error);
    }
  };

  const handleQuickAction = async (e) => {
    e.preventDefault();
    try {
      const activityData = {
        company_id: companyId,
        ...quickActionData,
        type: quickActionType
      };
      
      await axios.post(`${API}/quick-actions/${quickActionType === 'call' ? 'log-call' : quickActionType === 'email' ? 'send-email' : 'add-note'}`, activityData);
      
      setShowQuickAction(false);
      setQuickActionData({ subject: '', description: '', contact_id: '' });
      fetchActivities();
      fetchCompanyData(); // Refresh summary
    } catch (error) {
      console.error('Error performing quick action:', error);
    }
  };

  if (loading || !company) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="animate-spin rounded-full h-32 w-32 border-b-2 border-blue-600"></div>
      </div>
    );
  }

  const tabs = [
    { id: 'overview', label: 'Overview', icon: Building2 },
    { id: 'contacts', label: `Contacts (${summary?.stats?.contacts || 0})`, icon: Users },
    { id: 'jobs', label: `Jobs (${summary?.stats?.jobs || 0})`, icon: Briefcase },
    { id: 'candidates', label: `Candidates (${summary?.stats?.candidates || 0})`, icon: UserCheck },
    { id: 'activities', label: `Activities (${summary?.stats?.activities || 0})`, icon: Activity }
  ];

  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleDateString('en-US', { 
      year: 'numeric', 
      month: 'short', 
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  const getActivityIcon = (type) => {
    switch (type) {
      case 'call': return Phone;
      case 'email': return Mail;
      case 'meeting': return Calendar;
      default: return Edit;
    }
  };

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <div className="bg-white shadow-sm border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between py-6">
            <div className="flex items-center">
              <button
                onClick={() => navigate('/')}
                className="mr-4 p-2 rounded-md hover:bg-gray-100"
              >
                <ArrowLeft className="h-5 w-5 text-gray-600" />
              </button>
              <div>
                <h1 className="text-2xl font-bold text-gray-900">{company.name}</h1>
                <div className="flex items-center mt-1 space-x-4 text-sm text-gray-600">
                  {company.industry && (
                    <span className="flex items-center">
                      <Tag className="h-4 w-4 mr-1" />
                      {company.industry}
                    </span>
                  )}
                  {company.location && (
                    <span className="flex items-center">
                      <MapPin className="h-4 w-4 mr-1" />
                      {company.location}
                    </span>
                  )}
                  {company.website && (
                    <a href={company.website} target="_blank" rel="noopener noreferrer" className="flex items-center hover:text-blue-600">
                      <Globe className="h-4 w-4 mr-1" />
                      Website
                    </a>
                  )}
                </div>
              </div>
            </div>
            
            {/* Quick Actions */}
            <div className="flex space-x-2">
              <button
                onClick={() => { setQuickActionType('call'); setShowQuickAction(true); }}
                className="inline-flex items-center px-3 py-2 border border-gray-300 rounded-md shadow-sm text-sm font-medium text-gray-700 bg-white hover:bg-gray-50"
              >
                <Phone className="h-4 w-4 mr-2" />
                Log Call
              </button>
              <button
                onClick={() => { setQuickActionType('email'); setShowQuickAction(true); }}
                className="inline-flex items-center px-3 py-2 border border-gray-300 rounded-md shadow-sm text-sm font-medium text-gray-700 bg-white hover:bg-gray-50"
              >
                <Mail className="h-4 w-4 mr-2" />
                Log Email
              </button>
              <button
                onClick={() => { setQuickActionType('note'); setShowQuickAction(true); }}
                className="inline-flex items-center px-3 py-2 border border-transparent rounded-md shadow-sm text-sm font-medium text-white bg-blue-600 hover:bg-blue-700"
              >
                <Plus className="h-4 w-4 mr-2" />
                Add Note
              </button>
            </div>
          </div>
          
          {/* Status and Stats Bar */}
          <div className="flex items-center justify-between pb-4">
            <span className={`px-3 py-1 rounded-full text-sm font-medium ${
              company.status === 'active' 
                ? 'bg-green-100 text-green-800' 
                : company.status === 'prospect'
                ? 'bg-yellow-100 text-yellow-800'
                : 'bg-gray-100 text-gray-800'
            }`}>
              {company.status.charAt(0).toUpperCase() + company.status.slice(1)}
            </span>
            
            <div className="flex space-x-6 text-sm text-gray-600">
              <span>{summary?.stats?.contacts || 0} Contacts</span>
              <span>{summary?.stats?.jobs || 0} Jobs</span>
              <span>{summary?.stats?.candidates || 0} Candidates</span>
              <span>{summary?.stats?.activities || 0} Activities</span>
            </div>
          </div>
        </div>
      </div>

      {/* Tab Navigation */}
      <div className="bg-white border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <nav className="flex space-x-8">
            {tabs.map((tab) => {
              const Icon = tab.icon;
              return (
                <button
                  key={tab.id}
                  onClick={() => setActiveTab(tab.id)}
                  className={`py-4 px-1 border-b-2 font-medium text-sm flex items-center ${
                    activeTab === tab.id
                      ? 'border-blue-500 text-blue-600'
                      : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                  }`}
                >
                  <Icon className="h-4 w-4 mr-2" />
                  {tab.label}
                </button>
              );
            })}
          </nav>
        </div>
      </div>

      {/* Tab Content */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {activeTab === 'overview' && (
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
            {/* Company Details */}
            <div className="lg:col-span-2 space-y-6">
              <div className="bg-white rounded-lg shadow-sm p-6">
                <h3 className="text-lg font-medium text-gray-900 mb-4">Company Information</h3>
                <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                  <div>
                    <label className="block text-sm font-medium text-gray-500">Industry</label>
                    <p className="mt-1 text-sm text-gray-900">{company.industry || 'Not specified'}</p>
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-500">Company Size</label>
                    <p className="mt-1 text-sm text-gray-900">{company.size || 'Not specified'}</p>
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-500">Location</label>
                    <p className="mt-1 text-sm text-gray-900">{company.location || 'Not specified'}</p>
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-500">Website</label>
                    {company.website ? (
                      <a href={company.website} target="_blank" rel="noopener noreferrer" className="mt-1 text-sm text-blue-600 hover:text-blue-800">
                        {company.website}
                      </a>
                    ) : (
                      <p className="mt-1 text-sm text-gray-900">Not specified</p>
                    )}
                  </div>
                </div>
                {company.description && (
                  <div className="mt-4">
                    <label className="block text-sm font-medium text-gray-500">Description</label>
                    <p className="mt-1 text-sm text-gray-900">{company.description}</p>
                  </div>
                )}
              </div>
            </div>

            {/* Recent Activity & Quick Stats */}
            <div className="space-y-6">
              <div className="bg-white rounded-lg shadow-sm p-6">
                <h3 className="text-lg font-medium text-gray-900 mb-4">Recent Activity</h3>
                <div className="space-y-3">
                  {summary?.recent_activities?.length > 0 ? (
                    summary.recent_activities.slice(0, 5).map((activity) => {
                      const Icon = getActivityIcon(activity.type);
                      return (
                        <div key={activity.id} className="flex items-start space-x-3">
                          <div className="flex-shrink-0">
                            <Icon className="h-4 w-4 text-gray-400 mt-1" />
                          </div>
                          <div className="min-w-0 flex-1">
                            <p className="text-sm font-medium text-gray-900">{activity.subject}</p>
                            <p className="text-sm text-gray-500">{formatDate(activity.created_at)}</p>
                          </div>
                        </div>
                      );
                    })
                  ) : (
                    <p className="text-sm text-gray-500">No recent activity</p>
                  )}
                </div>
              </div>
            </div>
          </div>
        )}

        {activeTab === 'contacts' && (
          <div className="bg-white rounded-lg shadow-sm">
            <div className="px-6 py-4 border-b border-gray-200 flex justify-between items-center">
              <h3 className="text-lg font-medium text-gray-900">Contacts</h3>
              <button className="inline-flex items-center px-4 py-2 border border-transparent rounded-md shadow-sm text-sm font-medium text-white bg-blue-600 hover:bg-blue-700">
                <Plus className="h-4 w-4 mr-2" />
                Add Contact
              </button>
            </div>
            <div className="overflow-x-auto">
              <table className="min-w-full divide-y divide-gray-200">
                <thead className="bg-gray-50">
                  <tr>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Name</th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Role</th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Email</th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Phone</th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Primary</th>
                  </tr>
                </thead>
                <tbody className="bg-white divide-y divide-gray-200">
                  {contacts.map((contact) => (
                    <tr key={contact.id} className="hover:bg-gray-50">
                      <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">{contact.name}</td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">{contact.role || '-'}</td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">{contact.email || '-'}</td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">{contact.phone || '-'}</td>
                      <td className="px-6 py-4 whitespace-nowrap">
                        {contact.is_primary && (
                          <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-blue-100 text-blue-800">
                            Primary
                          </span>
                        )}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
              {contacts.length === 0 && (
                <div className="text-center py-12">
                  <Users className="mx-auto h-12 w-12 text-gray-400" />
                  <h3 className="mt-2 text-sm font-medium text-gray-900">No contacts</h3>
                  <p className="mt-1 text-sm text-gray-500">Get started by adding a contact for this company.</p>
                </div>
              )}
            </div>
          </div>
        )}

        {activeTab === 'jobs' && (
          <div className="space-y-6">
            {jobs.map((job) => (
              <div key={job.id} className="bg-white rounded-lg shadow-sm p-6">
                <div className="flex items-start justify-between">
                  <div className="flex-1">
                    <h3 className="text-lg font-medium text-gray-900">{job.title}</h3>
                    <div className="mt-2 flex items-center space-x-4 text-sm text-gray-500">
                      <span>{job.department}</span>
                      <span>•</span>
                      <span>{job.location}</span>
                      <span>•</span>
                      <span>{job.job_type}</span>
                      <span>•</span>
                      <span>{job.experience_level}</span>
                    </div>
                    {job.salary_range && (
                      <p className="mt-1 text-sm font-medium text-green-600">{job.salary_range}</p>
                    )}
                    {job.description && (
                      <p className="mt-3 text-sm text-gray-600">{job.description}</p>
                    )}
                  </div>
                  <span className={`ml-4 inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${
                    job.status === 'open' 
                      ? 'bg-green-100 text-green-800' 
                      : job.status === 'filled'
                      ? 'bg-blue-100 text-blue-800'
                      : 'bg-gray-100 text-gray-800'
                  }`}>
                    {job.status}
                  </span>
                </div>
                <div className="mt-4 text-xs text-gray-500">
                  Posted {formatDate(job.posted_date)}
                </div>
              </div>
            ))}
            {jobs.length === 0 && (
              <div className="bg-white rounded-lg shadow-sm p-12 text-center">
                <Briefcase className="mx-auto h-12 w-12 text-gray-400" />
                <h3 className="mt-2 text-sm font-medium text-gray-900">No jobs</h3>
                <p className="mt-1 text-sm text-gray-500">No jobs have been posted for this company yet.</p>
              </div>
            )}
          </div>
        )}

        {activeTab === 'candidates' && (
          <div className="bg-white rounded-lg shadow-sm">
            <div className="px-6 py-4 border-b border-gray-200">
              <h3 className="text-lg font-medium text-gray-900">Candidates</h3>
            </div>
            <div className="overflow-x-auto">
              <table className="min-w-full divide-y divide-gray-200">
                <thead className="bg-gray-50">
                  <tr>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Name</th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Email</th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Experience</th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Status</th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Applied</th>
                  </tr>
                </thead>
                <tbody className="bg-white divide-y divide-gray-200">
                  {candidates.map((candidate) => (
                    <tr key={candidate.id} className="hover:bg-gray-50">
                      <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">{candidate.name}</td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">{candidate.email || '-'}</td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                        {candidate.experience_years ? `${candidate.experience_years} years` : '-'}
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap">
                        <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${
                          candidate.status === 'hired' 
                            ? 'bg-green-100 text-green-800'
                            : candidate.status === 'interview'
                            ? 'bg-blue-100 text-blue-800'
                            : candidate.status === 'rejected'
                            ? 'bg-red-100 text-red-800'
                            : 'bg-gray-100 text-gray-800'
                        }`}>
                          {candidate.status}
                        </span>
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                        {formatDate(candidate.submitted_date)}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
              {candidates.length === 0 && (
                <div className="text-center py-12">
                  <UserCheck className="mx-auto h-12 w-12 text-gray-400" />
                  <h3 className="mt-2 text-sm font-medium text-gray-900">No candidates</h3>
                  <p className="mt-1 text-sm text-gray-500">No candidates have been submitted for this company yet.</p>
                </div>
              )}
            </div>
          </div>
        )}

        {activeTab === 'activities' && (
          <div className="space-y-4">
            {activities.map((activity) => {
              const Icon = getActivityIcon(activity.type);
              return (
                <div key={activity.id} className="bg-white rounded-lg shadow-sm p-6">
                  <div className="flex items-start space-x-3">
                    <div className="flex-shrink-0">
                      <div className={`p-2 rounded-full ${
                        activity.type === 'call' 
                          ? 'bg-green-100'
                          : activity.type === 'email'
                          ? 'bg-blue-100'
                          : 'bg-gray-100'
                      }`}>
                        <Icon className={`h-4 w-4 ${
                          activity.type === 'call' 
                            ? 'text-green-600'
                            : activity.type === 'email'
                            ? 'text-blue-600'
                            : 'text-gray-600'
                        }`} />
                      </div>
                    </div>
                    <div className="min-w-0 flex-1">
                      <div className="flex items-center justify-between">
                        <h4 className="text-sm font-medium text-gray-900">{activity.subject}</h4>
                        <span className="text-sm text-gray-500">{formatDate(activity.created_at)}</span>
                      </div>
                      {activity.description && (
                        <p className="mt-2 text-sm text-gray-600">{activity.description}</p>
                      )}
                      <p className="mt-1 text-xs text-gray-500">by {activity.created_by}</p>
                    </div>
                  </div>
                </div>
              );
            })}
            {activities.length === 0 && (
              <div className="bg-white rounded-lg shadow-sm p-12 text-center">
                <Activity className="mx-auto h-12 w-12 text-gray-400" />
                <h3 className="mt-2 text-sm font-medium text-gray-900">No activities</h3>
                <p className="mt-1 text-sm text-gray-500">No activities have been logged for this company yet.</p>
              </div>
            )}
          </div>
        )}
      </div>

      {/* Quick Action Modal */}
      {showQuickAction && (
        <div className="fixed inset-0 bg-gray-600 bg-opacity-50 flex items-center justify-center p-4 z-50">
          <div className="bg-white rounded-lg shadow-xl max-w-md w-full">
            <div className="px-6 py-4 border-b border-gray-200">
              <h3 className="text-lg font-medium text-gray-900">
                {quickActionType === 'call' ? 'Log Call' : 
                 quickActionType === 'email' ? 'Log Email' : 'Add Note'}
              </h3>
            </div>
            <form onSubmit={handleQuickAction} className="px-6 py-4 space-y-4">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Subject *
                </label>
                <input
                  type="text"
                  required
                  value={quickActionData.subject}
                  onChange={(e) => setQuickActionData({...quickActionData, subject: e.target.value})}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  placeholder={`Enter ${quickActionType} subject`}
                />
              </div>
              
              {contacts.length > 0 && (
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Contact (Optional)
                  </label>
                  <select
                    value={quickActionData.contact_id}
                    onChange={(e) => setQuickActionData({...quickActionData, contact_id: e.target.value})}
                    className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  >
                    <option value="">Select a contact</option>
                    {contacts.map((contact) => (
                      <option key={contact.id} value={contact.id}>
                        {contact.name} {contact.role && `(${contact.role})`}
                      </option>
                    ))}
                  </select>
                </div>
              )}
              
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Description
                </label>
                <textarea
                  rows={3}
                  value={quickActionData.description}
                  onChange={(e) => setQuickActionData({...quickActionData, description: e.target.value})}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  placeholder="Add details..."
                />
              </div>
              
              <div className="flex justify-end space-x-3 pt-4">
                <button
                  type="button"
                  onClick={() => setShowQuickAction(false)}
                  className="px-4 py-2 border border-gray-300 rounded-md text-sm font-medium text-gray-700 hover:bg-gray-50"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  className="px-4 py-2 border border-transparent rounded-md shadow-sm text-sm font-medium text-white bg-blue-600 hover:bg-blue-700"
                >
                  {quickActionType === 'call' ? 'Log Call' : 
                   quickActionType === 'email' ? 'Log Email' : 'Add Note'}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
};

export default CompanyProfile;