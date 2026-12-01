using Microsoft.Z3;
namespace _25AoC
{
    internal class Day12
    {
        public static void Execute()
        {
            StreamReader sr = new StreamReader("Inputs/Input12.txt");
            for (int i = 0; i < 30; i++) sr.ReadLine();
            int correct = 0; string? l;
            while((l = sr.ReadLine()) != null)
                correct += l.Split(' ')[1..].Select(x => int.Parse(x)).Sum() <= (int.Parse(l.Split(' ')[0][0..2]) / 3) * (int.Parse(l.Split(' ')[0][3..5]) / 3) ? 1 : 0;
            Console.WriteLine(correct);
        }


    }
}
