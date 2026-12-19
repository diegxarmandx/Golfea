import { StyleSheet, Text, View } from "react-native";
import { StatusBar } from "expo-status-bar";
import { SafeAreaView } from "react-native-safe-area-context";
import { colors, spacing } from "../theme/tokens";

export default function HomeScreen() {
  return (
    <SafeAreaView style={styles.screen}>
      <StatusBar style="dark" />
      <View style={styles.content}>
        <Text accessibilityRole="header" style={styles.title}>
          Golfea
        </Text>
        <Text style={styles.description}>Entorno de desarrollo listo.</Text>
      </View>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  screen: {
    flex: 1,
    backgroundColor: colors.background,
    justifyContent: "center",
  },
  content: {
    padding: spacing.large,
    gap: spacing.small,
    alignItems: "center",
  },
  title: {
    color: colors.text,
    fontSize: 32,
    fontWeight: "600",
  },
  description: {
    color: colors.muted,
    fontSize: 16,
    textAlign: "center",
  },
});
