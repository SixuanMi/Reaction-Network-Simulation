import argparse
import os
from reaction_network import ReactionNetwork
from reaction_rate import create_rate_calculator
from kinetic_simulator import KineticSimulator
from visualization import Visualizer


def main():
    """
    Chemical Reaction Kinetic Simulator Main Program
    """
    # 解析命令行参数
    parser = argparse.ArgumentParser(description='Chemical Reaction Kinetic Simulator')
    parser.add_argument('--reactions', required=True, help='Reaction network CSV file path')
    parser.add_argument('--initial', required=True, help='Initial concentrations CSV file path')
    parser.add_argument('--temperature', type=float, required=True, help='Reaction temperature (K)')
    parser.add_argument('--steps', type=int, required=True, help='Number of simulation steps')
    parser.add_argument('--phase', required=True, choices=['gas', 'liquid'], help='Reaction phase')
    parser.add_argument('--time-step', type=float, default=1e-6, help='Time step (s)')
    parser.add_argument('--output-dir', default='./results', help='Output directory')
    
    args = parser.parse_args()
    
    # 创建输出目录
    os.makedirs(args.output_dir, exist_ok=True)
    
    try:
        # 1. Building reaction network
        print("Building reaction network...")
        network = ReactionNetwork()
        network.load_reactions_from_csv(args.reactions)
        network.load_initial_concentrations_from_csv(args.initial)
        
        # Validate reaction network
        if not network.validate_network():
            print("Reaction network validation failed")
            return
        
        # 2. Creating reaction rate calculator
        print("Creating reaction rate calculator...")
        rate_calculator = create_rate_calculator(args.phase, args.temperature)
        
        # 3. Creating kinetic simulator
        print("Creating kinetic simulator...")
        simulator = KineticSimulator(
            network=network,
            rate_calculator=rate_calculator,
            time_step=args.time_step
        )
        
        # 4. Running simulation
        print("Running simulation...")
        if not simulator.run(args.steps):
            print("Simulation failed")
            return
        
        # 5. Saving results
        print("Saving results...")
        # Save final concentrations
        final_concentrations_path = os.path.join(args.output_dir, 'final_concentrations.csv')
        simulator.save_final_final_concentrations_to_csv(final_concentrations_path)
        print(f"Final concentrations saved to: {final_concentrations_path}")
        
        # Save concentration history
        concentration_history_path = os.path.join(args.output_dir, 'concentration_history.csv')
        simulator.save_concentration_history_to_csv(concentration_history_path)
        print(f"Concentration history saved to: {concentration_history_path}")
        
        # 6. Generating visualizations
        print("Generating visualizations...")
        concentration_history = simulator.get_concentration_history()
        visualizer = Visualizer(concentration_history)
        
        # Generate all plots
        visualizer.generate_all_plots(save_dir=args.output_dir)
        print(f"Visualization plots saved to: {args.output_dir}")
        
        # 7. Simulation summary
        print("\nSimulation Summary:")
        print(f"Reaction temperature: {args.temperature} K")
        print(f"Number of steps: {args.steps}")
        print(f"Time step: {args.time_step}")
        print(f"Total simulation time: {args.steps * args.time_step:.2e}")
        
        print("\nFinal Species Concentrations:")
        final_concentrations = simulator.get_current_concentrations()
        for species, concentration in sorted(final_concentrations.items()):
            print(f"  {species}: {concentration:.4f}%")
        
        print(f"\nAll results saved to directory: {args.output_dir}")
        
    except Exception as e:
        print(f"Program execution error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()
