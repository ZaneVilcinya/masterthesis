// Step 1 of replacing the articles: archive all published thesis articles
for (Knowledge__kav k : [SELECT KnowledgeArticleId FROM Knowledge__kav
                         WHERE PublishStatus = 'Online' AND ThesisExternalID__c != null]) {
    KbManagement.PublishingService.archiveOnlineArticle(k.KnowledgeArticleId, null);
}
