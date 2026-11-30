export const path = (suffix = '') => `${import.meta.env.BASE_URL.replace(/\/$/, '')}/${suffix.replace(/^\//, '')}`;
