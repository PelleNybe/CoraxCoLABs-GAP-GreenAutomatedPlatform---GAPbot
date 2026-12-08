import { render, screen, fireEvent, cleanup } from '@testing-library/react';
import { describe, it, expect, afterEach } from 'vitest';
import SwarmFleet from './SwarmFleet';

afterEach(() => {
  cleanup();
});

describe('SwarmFleet Component', () => {
  it('renders all 4 GAP cyber-physical fleet units', () => {
    render(<SwarmFleet />);
    expect(screen.getAllByText('GAPbot').length).toBeGreaterThan(0);
    expect(screen.getAllByText('GAPcrawler').length).toBeGreaterThan(0);
    expect(screen.getAllByText('GAPdrone').length).toBeGreaterThan(0);
    expect(screen.getAllByText('GAPpod').length).toBeGreaterThan(0);
    expect(screen.getByText(/NIST FIPS 203 ML-KEM/i)).toBeInTheDocument();
  });

  it('switches CBBA capability matcher scenarios interactively', () => {
    render(<SwarmFleet />);
    expect(screen.getByText(/STANAG 4680 Subsurface Minefield Clearing/i)).toBeInTheDocument();

    fireEvent.click(screen.getByRole('button', { name: /Mining & Hazmat/i }));
    expect(screen.getByText(/Underground Gas Plume Tracing & Rock Bolt NDT/i)).toBeInTheDocument();

    fireEvent.click(screen.getByRole('button', { name: /Commercial Forestry/i }));
    expect(screen.getByText(/GAP ForestFlow: Windthrow Clearance & EUDR TRACES/i)).toBeInTheDocument();
  });
});
