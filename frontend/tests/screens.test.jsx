import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, expect, it, vi } from 'vitest';

import { AssetDetail } from '../src/AssetDetail';
import { AssetList } from '../src/AssetList';
import { TransferForm } from '../src/TransferForm';

describe('key screens', () => {
  it('renders list', () => {
    render(<AssetList assets={[{ id: 'A1', name: 'Crane' }]} />);
    expect(screen.getByText('Crane')).toBeInTheDocument();
  });

  it('renders detail', () => {
    render(<AssetDetail asset={{ name: 'Excavator', owner: 'SiteA', status: 'available' }} />);
    expect(screen.getByText('Owner: SiteA')).toBeInTheDocument();
  });

  it('submits transfer', async () => {
    const onTransfer = vi.fn();
    const user = userEvent.setup();
    render(<TransferForm onTransfer={onTransfer} />);
    await user.type(screen.getByLabelText('Transfer To'), 'SiteB');
    await user.click(screen.getByRole('button', { name: 'Transfer' }));
    expect(onTransfer).toHaveBeenCalledWith('SiteB');
  });
});
