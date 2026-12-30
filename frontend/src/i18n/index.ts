import i18n from "i18next";
import { initReactI18next } from "react-i18next";
import authFr from "./locales/fr/auth.json";
import homeFr from "./locales/fr/home.json";

i18n.use(initReactI18next).init({
    lng: "fr",
    fallbackLng: "fr",
    ns: ["auth", "home"],
    defaultNS: "auth",
    resources: {
        fr: { auth: authFr, home: homeFr },
    },
    interpolation: {
        escapeValue: false,
    },
});

export default i18n;
