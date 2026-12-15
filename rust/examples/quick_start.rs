use crawlora_trustpilot::{
    Client, ModelTrustpilotBusinessProfileResponseDoc, TrustpilotBusinessParams,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .trustpilot
        .business(TrustpilotBusinessParams {
            slug: Some("www.ikea.com".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelTrustpilotBusinessProfileResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
