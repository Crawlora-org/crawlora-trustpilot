import { TrustpilotClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new TrustpilotClient({ apiKey });

  const business = await client.business({ slug: "www.ikea.com" });
  console.log("business", business);
  const businessReviews = await client.businessReviews({ slug: "www.ikea.com", page: 1 });
  console.log("businessReviews", businessReviews);
