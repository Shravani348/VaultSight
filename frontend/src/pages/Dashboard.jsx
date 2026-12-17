import { useEffect, useState } from 'react';
import {
  getBackendHealth,
  getDatabaseHealth,
} from '../services/healthService.js';

const getErrorMessage = (err, fallback) => {
  if (err?.response?.data?.detail) {
    return err.response.data.detail;
  }
  if (err?.code === 'ECONNABORTED') {
    return 'Request timed out after 5 seconds.';
  }
  return err?.message || fallback;
};

function Dashboard() {
  const [apiState, setApiState] = useState({
    loading: true,
    data: null,
    error: '',
  });
  const [dbState, setDbState] = useState({
    loading: true,
    data: null,
    error: '',
  });

  useEffect(() => {
    let isMounted = true;

    const checkBackend = async () => {
      try {
        const data = await getBackendHealth();
        if (!isMounted) return;

        if (data?.status !== 'healthy') {
          setApiState((prev) => ({
            ...prev,
            data: null,
            error: 'Unexpected health check response from the backend API.',
          }));
          return;
        }

        setApiState((prev) => ({
          ...prev,
          data,
          error: '',
        }));
      } catch (err) {
        if (!isMounted) return;
        setApiState((prev) => ({
          ...prev,
          data: null,
          error: getErrorMessage(
            err,
            'Unable to reach the VaultSight backend API.'
          ),
        }));
      } finally {
        if (isMounted) {
          setApiState((prev) => ({
            ...prev,
            loading: false,
          }));
        }
      }
    };

    const checkDatabase = async () => {
      try {
        const data = await getDatabaseHealth();
        if (!isMounted) return;

        if (data?.status !== 'healthy' || data?.database !== 'connected') {
          setDbState((prev) => ({
            ...prev,
            data: null,
            error: 'Unexpected health check response from the database check.',
          }));
          return;
        }

        setDbState((prev) => ({
          ...prev,
          data,
          error: '',
        }));
      } catch (err) {
        if (!isMounted) return;
        setDbState((prev) => ({
          ...prev,
          data: null,
          error: getErrorMessage(
            err,
            'Unable to reach the PostgreSQL database.'
          ),
        }));
      } finally {
        if (isMounted) {
          setDbState((prev) => ({
            ...prev,
            loading: false,
          }));
        }
      }
    };

    checkBackend();
    checkDatabase();

    return () => {
      isMounted = false;
    };
  }, []);

  const isLoading = apiState.loading || dbState.loading;
  const isApiHealthy = !apiState.loading && !apiState.error && apiState.data !== null;
  const isDbConnected = !dbState.loading && !dbState.error && dbState.data !== null;
  const allOperational = isApiHealthy && isDbConnected;

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 px-4 py-10 sm:px-6 lg:px-8">
      <div className="mx-auto max-w-4xl space-y-8">
        <header className="border-b border-slate-800 pb-6">
          <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
            <div>
              <h1 className="text-3xl font-bold tracking-tight text-white">
                VaultSight
              </h1>
              <p className="mt-1 text-sm text-slate-400 sm:text-base">
                Automated Insider Threat Detection and Behavioral Risk Analytics
              </p>
            </div>

            <div>
              {isLoading ? (
                <span className="inline-flex items-center gap-2 rounded-full border border-slate-700 bg-slate-900 px-3.5 py-1.5 text-xs font-medium text-slate-300">
                  <span className="h-2 w-2 animate-pulse rounded-full bg-amber-400" />
                  Checking system status...
                </span>
              ) : allOperational ? (
                <span className="inline-flex items-center gap-2 rounded-full border border-emerald-500/30 bg-emerald-500/10 px-3.5 py-1.5 text-xs font-medium text-emerald-300">
                  <span className="h-2 w-2 rounded-full bg-emerald-400" />
                  All systems operational
                </span>
              ) : (
                <span className="inline-flex items-center gap-2 rounded-full border border-rose-500/30 bg-rose-500/10 px-3.5 py-1.5 text-xs font-medium text-rose-300">
                  <span className="h-2 w-2 rounded-full bg-rose-400" />
                  System issue detected
                </span>
              )}
            </div>
          </div>
        </header>

        <main className="space-y-6">
          {isLoading && (
            <div
              role="status"
              className="rounded-xl border border-slate-800 bg-slate-900/80 p-5 text-sm text-slate-300"
            >
              Connecting to VaultSight backend API and PostgreSQL database...
            </div>
          )}

          {!isLoading && !allOperational && (
            <div
              role="alert"
              className="rounded-xl border border-rose-500/30 bg-rose-950/40 p-5"
            >
              <p className="text-sm font-semibold text-rose-300">
                System issue detected
              </p>
              <p className="mt-1 text-sm text-rose-200/90">
                One or more health checks failed. Review the service cards below for details.
              </p>
            </div>
          )}

          <section
            aria-label="System connection status"
            className="grid grid-cols-1 gap-5 sm:grid-cols-2"
          >
            <div className="rounded-xl border border-slate-800 bg-slate-900/80 p-6 shadow-sm">
              <div className="flex items-center justify-between">
                <h2 className="text-sm font-medium uppercase tracking-wider text-slate-400">
                  Backend API
                </h2>
                <span
                  className={`h-2.5 w-2.5 rounded-full ${
                    apiState.loading
                      ? 'animate-pulse bg-amber-400'
                      : isApiHealthy
                        ? 'bg-emerald-400'
                        : 'bg-rose-400'
                  }`}
                />
              </div>

              <p className="mt-4 text-2xl font-semibold text-white">
                {apiState.loading
                  ? 'Checking...'
                  : isApiHealthy
                    ? 'Healthy'
                    : 'Unavailable'}
              </p>
              <p className="mt-2 text-sm text-slate-400">
                {apiState.loading
                  ? 'Awaiting health response from FastAPI service.'
                  : isApiHealthy
                    ? `Service status: ${apiState.data.status}`
                    : apiState.error}
              </p>
            </div>

            <div className="rounded-xl border border-slate-800 bg-slate-900/80 p-6 shadow-sm">
              <div className="flex items-center justify-between">
                <h2 className="text-sm font-medium uppercase tracking-wider text-slate-400">
                  PostgreSQL Database
                </h2>
                <span
                  className={`h-2.5 w-2.5 rounded-full ${
                    dbState.loading
                      ? 'animate-pulse bg-amber-400'
                      : isDbConnected
                        ? 'bg-emerald-400'
                        : 'bg-rose-400'
                  }`}
                />
              </div>

              <p className="mt-4 text-2xl font-semibold text-white">
                {dbState.loading
                  ? 'Checking...'
                  : isDbConnected
                    ? 'Connected'
                    : 'Unavailable'}
              </p>
              <p className="mt-2 text-sm text-slate-400">
                {dbState.loading
                  ? 'Verifying database connectivity.'
                  : isDbConnected
                    ? `Database state: ${dbState.data.database}`
                    : dbState.error}
              </p>
            </div>
          </section>
        </main>
      </div>
    </div>
  );
}

export default Dashboard;
