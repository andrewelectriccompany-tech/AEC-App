import { cleanup, render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { afterEach, describe, expect, it, vi } from 'vitest';

import { App } from '../src/App';

const token = 'test-token';

afterEach(() => {
  vi.restoreAllMocks();
  cleanup();
});

describe('App live flow', () => {
  it('loads assets and renders detail', async () => {
    vi.spyOn(globalThis, 'fetch').mockImplementation((url, options) => {
      if (String(url).includes('/assets?') && options?.method !== 'POST') {
        return Promise.resolve(
          new Response(JSON.stringify([{ id: 'A1', name: 'Crane', owner: 'SiteA', status: 'available' }]))
        );
      }
      if (String(url).endsWith('/assets/A1')) {
        return Promise.resolve(
          new Response(JSON.stringify({ id: 'A1', name: 'Crane', owner: 'SiteA', status: 'available' }))
        );
      }
      return Promise.reject(new Error('unexpected request'));
    });

    render(<App token={token} />);

    await waitFor(() => expect(screen.getByText('Owner: SiteA')).toBeInTheDocument());
    expect(screen.getByRole('heading', { level: 2, name: 'Crane' })).toBeInTheDocument();
  });

  it('submits transfer and updates owner', async () => {
    const fetchMock = vi.spyOn(globalThis, 'fetch').mockImplementation((url, options) => {
      if (String(url).includes('/assets?') && options?.method !== 'POST') {
        return Promise.resolve(
          new Response(JSON.stringify([{ id: 'A1', name: 'Crane', owner: 'SiteA', status: 'available' }]))
        );
      }
      if (String(url).endsWith('/assets/A1') && (!options?.method || options.method === 'GET')) {
        return Promise.resolve(
          new Response(JSON.stringify({ id: 'A1', name: 'Crane', owner: 'SiteA', status: 'available' }))
        );
      }
      if (String(url).endsWith('/assets/A1/transfer')) {
        return Promise.resolve(
          new Response(JSON.stringify({ id: 'A1', name: 'Crane', owner: 'SiteB', status: 'available' }))
        );
      }
      return Promise.reject(new Error('unexpected request'));
    });

    const user = userEvent.setup();
    render(<App token={token} />);

    await waitFor(() => expect(screen.getByText('Owner: SiteA')).toBeInTheDocument());
    await user.type(screen.getByLabelText('Transfer To'), 'SiteB');
    await user.click(screen.getAllByRole('button', { name: 'Transfer' })[0]);

    await waitFor(() => expect(screen.getByText('Owner: SiteB')).toBeInTheDocument());
    expect(fetchMock).toHaveBeenCalled();
  });

  it('shows error state on API failure', async () => {
    vi.spyOn(globalThis, 'fetch').mockResolvedValue(
      new Response(JSON.stringify({ error: { message: 'Forbidden' } }), { status: 403 })
    );

    render(<App token={token} />);

    await waitFor(() => expect(screen.getByRole('alert')).toHaveTextContent('Forbidden'));
  });

  it('handles pagination controls state', async () => {
    vi.spyOn(globalThis, 'fetch').mockImplementation((url, options) => {
      if (String(url).includes('/assets?') && options?.method !== 'POST') {
        return Promise.resolve(
          new Response(JSON.stringify([{ id: 'A1', name: 'Crane', owner: 'SiteA', status: 'available' }]))
        );
      }
      if (String(url).endsWith('/assets/A1')) {
        return Promise.resolve(
          new Response(JSON.stringify({ id: 'A1', name: 'Crane', owner: 'SiteA', status: 'available' }))
        );
      }
      return Promise.reject(new Error('unexpected request'));
    });

    render(<App token={token} />);
    await waitFor(() => expect(screen.getByText('Owner: SiteA')).toBeInTheDocument());
    expect(screen.getByRole('button', { name: 'Prev' })).toBeDisabled();
    expect(screen.getByRole('button', { name: 'Next' })).toBeDisabled();
  });
});
