import { render, screen } from "@testing-library/react-native";
import HomeScreen from "../src/app/index";

test("renders the Spanish development placeholder", async () => {
  await render(<HomeScreen />);
  expect(screen.getByRole("header", { name: "Golfea" })).toBeTruthy();
  expect(screen.getByText("Entorno de desarrollo listo.")).toBeTruthy();
});
