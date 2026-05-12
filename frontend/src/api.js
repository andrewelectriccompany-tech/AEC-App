const BASE_URL = import.meta.env.VITE_API_BASE_URL ?? 'http://localhost:8000';

function authHeaders(token) {
  return {
    Authorization: `Bearer ${token}`,
    'Content-Type': 'application/json'
  };
}

async function request(path, options = {}) {
  const response = await fetch(`${BASE_URL}${path}`, options);
  if (!response.ok) {
    const body = await response.json().catch(() => ({}));
    throw new Error(body?.error?.message || `Request failed: ${response.status}`);
  }
  if (response.status === 204) return null;
  return response.json();
}

export const api = {
  listAssets(token, { limit = 50, offset = 0 } = {}) {
    return request(`/assets?limit=${limit}&offset=${offset}`, { headers: authHeaders(token) });
  },
  getAsset(id, token) {
    return request(`/assets/${id}`, { headers: authHeaders(token) });
  },
  transferAsset(id, to_owner, token) {
    return request(`/assets/${id}/transfer`, {
      method: 'POST',
      headers: authHeaders(token),
      body: JSON.stringify({ to_owner })
    });
  }
};
