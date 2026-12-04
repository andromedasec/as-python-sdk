from gql.dsl import DSLSchema
# File: andromeda/nonpublic/kuiper.proto
def list_trivial_fields_Permission(ds: DSLSchema):
    """ List all trivial fields of the Permission type """
    return (
        ds.Permission.name,
        ds.Permission.accessLevel,
        ds.Permission.sensitiveInformationExposure,
        ds.Permission.resourceExposure,
        ds.Permission.privilegeEscalationExposure,
        ds.Permission.score,
        ds.Permission.service,
        ds.Permission.serviceCriticality,
        ds.Permission.riskLevel,
        ds.Permission.usageLevel,
    )

# End of file: andromeda/nonpublic/kuiper.proto

# File: andromeda/nonpublic/graph/user_service.proto
def list_trivial_fields_UserOpsInsights(ds: DSLSchema):
    """ List all trivial fields of the UserOpsInsights type """
    return (
        ds.UserOpsInsights.type,
        ds.UserOpsInsights.isAccepted,
    )
def list_trivial_user_fields_UserOpsInsights(ds: DSLSchema):
    """ List trivial fields of the UserOpsInsights type accessible to USER role """
    return (
        ds.UserOpsInsights.type,
    )
def list_trivial_fields_ProviderUserOpsInsights(ds: DSLSchema):
    """ List all trivial fields of the ProviderUserOpsInsights type """
    return (
        ds.ProviderUserOpsInsights.type,
        ds.ProviderUserOpsInsights.isAccepted,
    )
def list_trivial_user_fields_ProviderUserOpsInsights(ds: DSLSchema):
    """ List trivial fields of the ProviderUserOpsInsights type accessible to USER role """
    return (
        ds.ProviderUserOpsInsights.type,
    )
def list_trivial_fields_AccountUserOpsInsights(ds: DSLSchema):
    """ List all trivial fields of the AccountUserOpsInsights type """
    return (
        ds.AccountUserOpsInsights.type,
        ds.AccountUserOpsInsights.isAccepted,
    )
def list_trivial_user_fields_AccountUserOpsInsights(ds: DSLSchema):
    """ List trivial fields of the AccountUserOpsInsights type accessible to USER role """
    return (
        ds.AccountUserOpsInsights.type,
    )
def list_trivial_fields_UserConnection(ds: DSLSchema):
    """ List all trivial fields of the UserConnection type """
    return (
    )
def list_trivial_fields_UserEdge(ds: DSLSchema):
    """ List all trivial fields of the UserEdge type """
    return (
    )
def list_trivial_fields_User(ds: DSLSchema):
    """ List all trivial fields of the User type """
    return (
        ds.User.id,
        ds.User.username,
        ds.User.alternateUsername,
        ds.User.blastRisk,
        ds.User.blastRiskLevel,
        ds.User.updatedAt,
        ds.User.originCreatedAt,
        ds.User.originUpdatedAt,
    )
def list_trivial_user_fields_User(ds: DSLSchema):
    """ List trivial fields of the User type accessible to USER role """
    return (
        ds.User.id,
        ds.User.username,
        ds.User.alternateUsername,
        ds.User.blastRisk,
    )
def list_trivial_fields_UserCacheData(ds: DSLSchema):
    """ List all trivial fields of the UserCacheData type """
    return (
        ds.UserCacheData.identityId,
        ds.UserCacheData.identityName,
        ds.UserCacheData.providerId,
        ds.UserCacheData.originId,
        ds.UserCacheData.isSourceOfTruth,
        ds.UserCacheData.isIncarnated,
        ds.UserCacheData.nodeIdentityOriginType,
        ds.UserCacheData.nodeIsSourceOfTruth,
        ds.UserCacheData.domain,
        ds.UserCacheData.risk,
        ds.UserCacheData.filterTrue,
        ds.UserCacheData.filterFalse,
    )
def list_trivial_fields_UserSyncInfo(ds: DSLSchema):
    """ List all trivial fields of the UserSyncInfo type """
    return (
    )
def list_trivial_fields_UserSyncInfoNode(ds: DSLSchema):
    """ List all trivial fields of the UserSyncInfoNode type """
    return (
        ds.UserSyncInfoNode.syncType,
    )
def list_trivial_fields_UserSyncedToConnection(ds: DSLSchema):
    """ List all trivial fields of the UserSyncedToConnection type """
    return (
    )
def list_trivial_fields_UserSyncedToEdge(ds: DSLSchema):
    """ List all trivial fields of the UserSyncedToEdge type """
    return (
    )
def list_trivial_fields_UserProviderAccessSummary(ds: DSLSchema):
    """ List all trivial fields of the UserProviderAccessSummary type """
    return (
        ds.UserProviderAccessSummary.count,
        ds.UserProviderAccessSummary.providerCategory,
    )
def list_trivial_user_fields_UserProviderAccessSummary(ds: DSLSchema):
    """ List trivial fields of the UserProviderAccessSummary type accessible to USER role """
    return (
        ds.UserProviderAccessSummary.count,
        ds.UserProviderAccessSummary.providerCategory,
    )
def list_trivial_fields_UserProviderDataConnection(ds: DSLSchema):
    """ List all trivial fields of the UserProviderDataConnection type """
    return (
    )
def list_trivial_fields_UserProviderDataEdge(ds: DSLSchema):
    """ List all trivial fields of the UserProviderDataEdge type """
    return (
    )
def list_trivial_fields_UserProviderData(ds: DSLSchema):
    """ List all trivial fields of the UserProviderData type """
    return (
        ds.UserProviderData.blastRisk,
        ds.UserProviderData.blastRiskLevel,
        ds.UserProviderData.isSynced,
    )
def list_trivial_fields_UserProviderAccountDataConnection(ds: DSLSchema):
    """ List all trivial fields of the UserProviderAccountDataConnection type """
    return (
    )
def list_trivial_fields_UserProviderAccountDataEdge(ds: DSLSchema):
    """ List all trivial fields of the UserProviderAccountDataEdge type """
    return (
    )
def list_trivial_fields_UserProviderAccountData(ds: DSLSchema):
    """ List all trivial fields of the UserProviderAccountData type """
    return (
        ds.UserProviderAccountData.blastRisk,
        ds.UserProviderAccountData.blastRiskLevel,
    )
def list_trivial_fields_UsersSummary(ds: DSLSchema):
    """ List all trivial fields of the UsersSummary type """
    return (
    )
def list_trivial_fields_UserGroupedByDomain(ds: DSLSchema):
    """ List all trivial fields of the UserGroupedByDomain type """
    return (
        ds.UserGroupedByDomain.domain,
        ds.UserGroupedByDomain.count,
    )

# End of file: andromeda/nonpublic/graph/user_service.proto

# File: andromeda/nonpublic/graph/gateway_events_service.proto
def list_trivial_fields_GatewayEventsConnection(ds: DSLSchema):
    """ List all trivial fields of the GatewayEventsConnection type """
    return (
    )
def list_trivial_fields_GatewayEventEdge(ds: DSLSchema):
    """ List all trivial fields of the GatewayEventEdge type """
    return (
    )
def list_trivial_fields_GatewayEvent(ds: DSLSchema):
    """ List all trivial fields of the GatewayEvent type """
    return (
        ds.GatewayEvent.timestamp,
        ds.GatewayEvent.tenantId,
        ds.GatewayEvent.requestId,
        ds.GatewayEvent.delegatorSubject,
        ds.GatewayEvent.sessionId,
        ds.GatewayEvent.agentId,
        ds.GatewayEvent.agentName,
        ds.GatewayEvent.applicationId,
        ds.GatewayEvent.applicationSlug,
        ds.GatewayEvent.applicationName,
        ds.GatewayEvent.toolName,
        ds.GatewayEvent.policyId,
        ds.GatewayEvent.callIndex,
        ds.GatewayEvent.httpStatus,
        ds.GatewayEvent.status,
        ds.GatewayEvent.credentialMode,
        ds.GatewayEvent.sourceIp,
        ds.GatewayEvent.latencyMs,
        ds.GatewayEvent.modelIntent,
        ds.GatewayEvent.userIntent,
        ds.GatewayEvent.outcome,
        ds.GatewayEvent.errorReason,
        ds.GatewayEvent.connectionId,
        ds.GatewayEvent.gatewayId,
        ds.GatewayEvent.resourcePath,
        ds.GatewayEvent.networkCheck,
        ds.GatewayEvent.sensitiveData,
        ds.GatewayEvent.orgPolicyId,
        ds.GatewayEvent.orgPolicyName,
        ds.GatewayEvent.orgEffect,
        ds.GatewayEvent.scanState,
        ds.GatewayEvent.accessPolicyId,
        ds.GatewayEvent.policyName,
        ds.GatewayEvent.accessRequestId,
        ds.GatewayEvent.inventoryAgentId,
    )
def list_trivial_fields_AgentGatewayNetworkRestrictionPreview(ds: DSLSchema):
    """ List all trivial fields of the AgentGatewayNetworkRestrictionPreview type """
    return (
        ds.AgentGatewayNetworkRestrictionPreview.blockedCalls,
        ds.AgentGatewayNetworkRestrictionPreview.checkedCalls,
        ds.AgentGatewayNetworkRestrictionPreview.blockedAddresses,
        ds.AgentGatewayNetworkRestrictionPreview.windowStart,
    )
def list_trivial_fields_AgentGatewayNetworkSourceAddress(ds: DSLSchema):
    """ List all trivial fields of the AgentGatewayNetworkSourceAddress type """
    return (
        ds.AgentGatewayNetworkSourceAddress.sourceIp,
        ds.AgentGatewayNetworkSourceAddress.calls,
        ds.AgentGatewayNetworkSourceAddress.lastSeen,
        ds.AgentGatewayNetworkSourceAddress.lastAgentName,
    )

# End of file: andromeda/nonpublic/graph/gateway_events_service.proto

# File: andromeda/nonpublic/graph/andromeda_agent_group.proto
def list_trivial_fields_AndromedaAgentGroup(ds: DSLSchema):
    """ List all trivial fields of the AndromedaAgentGroup type """
    return (
        ds.AndromedaAgentGroup.id,
        ds.AndromedaAgentGroup.name,
        ds.AndromedaAgentGroup.description,
    )
def list_trivial_fields_AgentGroupMembers(ds: DSLSchema):
    """ List all trivial fields of the AgentGroupMembers type """
    return (
    )
def list_trivial_fields_AgentGroupAgentMembersDataConnection(ds: DSLSchema):
    """ List all trivial fields of the AgentGroupAgentMembersDataConnection type """
    return (
    )
def list_trivial_fields_AgentGroupAgentMembersDataEdge(ds: DSLSchema):
    """ List all trivial fields of the AgentGroupAgentMembersDataEdge type """
    return (
    )
def list_trivial_fields_AndromedaAgentGroupEdge(ds: DSLSchema):
    """ List all trivial fields of the AndromedaAgentGroupEdge type """
    return (
    )
def list_trivial_fields_AndromedaAgentGroupConnection(ds: DSLSchema):
    """ List all trivial fields of the AndromedaAgentGroupConnection type """
    return (
    )
def list_trivial_fields_AgentGroupsSummary(ds: DSLSchema):
    """ List all trivial fields of the AgentGroupsSummary type """
    return (
    )

# End of file: andromeda/nonpublic/graph/andromeda_agent_group.proto

# File: andromeda/nonpublic/graph/andromeda_agent_access_policy_bundle.proto
def list_trivial_fields_AgentAccessPolicyBundleData(ds: DSLSchema):
    """ List all trivial fields of the AgentAccessPolicyBundleData type """
    return (
        ds.AgentAccessPolicyBundleData.id,
        ds.AgentAccessPolicyBundleData.name,
        ds.AgentAccessPolicyBundleData.description,
        ds.AgentAccessPolicyBundleData.category,
        ds.AgentAccessPolicyBundleData.ownerIdentityId,
        ds.AgentAccessPolicyBundleData.referencedPolicyCount,
        ds.AgentAccessPolicyBundleData.bindingCount,
        ds.AgentAccessPolicyBundleData.updatedAt,
    )
def list_trivial_fields_AgentAccessPolicyBundleEdge(ds: DSLSchema):
    """ List all trivial fields of the AgentAccessPolicyBundleEdge type """
    return (
    )
def list_trivial_fields_AgentAccessPolicyBundlesConnection(ds: DSLSchema):
    """ List all trivial fields of the AgentAccessPolicyBundlesConnection type """
    return (
    )

# End of file: andromeda/nonpublic/graph/andromeda_agent_access_policy_bundle.proto

# File: andromeda/nonpublic/graph/explorer_drifts_service.proto
def list_trivial_fields_ExplorerDriftComparisonData(ds: DSLSchema):
    """ List all trivial fields of the ExplorerDriftComparisonData type """
    return (
        ds.ExplorerDriftComparisonData.driftPayload,
    )
def list_trivial_fields_ExplorerDriftConnection(ds: DSLSchema):
    """ List all trivial fields of the ExplorerDriftConnection type """
    return (
    )
def list_trivial_fields_ExplorerDriftEdge(ds: DSLSchema):
    """ List all trivial fields of the ExplorerDriftEdge type """
    return (
    )
def list_trivial_fields_ExplorerDriftNode(ds: DSLSchema):
    """ List all trivial fields of the ExplorerDriftNode type """
    return (
        ds.ExplorerDriftNode.id,
        ds.ExplorerDriftNode.driftName,
        ds.ExplorerDriftNode.createdAt,
        ds.ExplorerDriftNode.isBaseline,
    )
def list_trivial_fields_ExplorerDriftModificationConnection(ds: DSLSchema):
    """ List all trivial fields of the ExplorerDriftModificationConnection type """
    return (
    )
def list_trivial_fields_ResourceDriftModificationData(ds: DSLSchema):
    """ List all trivial fields of the ResourceDriftModificationData type """
    return (
        ds.ResourceDriftModificationData.resourceId,
        ds.ResourceDriftModificationData.resourceName,
        ds.ResourceDriftModificationData.modificationType,
        ds.ResourceDriftModificationData.isDeleted,
    )
def list_trivial_fields_ResourceAccessDrift(ds: DSLSchema):
    """ List all trivial fields of the ResourceAccessDrift type """
    return (
        ds.ResourceAccessDrift.humanAdded,
        ds.ResourceAccessDrift.humanRemoved,
        ds.ResourceAccessDrift.nhiAdded,
        ds.ResourceAccessDrift.nhiRemoved,
        ds.ResourceAccessDrift.agentAdded,
        ds.ResourceAccessDrift.agentRemoved,
    )
def list_trivial_fields_ExplorerDriftViewSummary(ds: DSLSchema):
    """ List all trivial fields of the ExplorerDriftViewSummary type """
    return (
        ds.ExplorerDriftViewSummary.totalCount,
        ds.ExplorerDriftViewSummary.addedCount,
        ds.ExplorerDriftViewSummary.removedCount,
        ds.ExplorerDriftViewSummary.modifiedCount,
    )
def list_trivial_fields_ResourceHumanAccessDriftConnection(ds: DSLSchema):
    """ List all trivial fields of the ResourceHumanAccessDriftConnection type """
    return (
    )
def list_trivial_fields_ResourceHumanAccessDriftEdge(ds: DSLSchema):
    """ List all trivial fields of the ResourceHumanAccessDriftEdge type """
    return (
        ds.ResourceHumanAccessDriftEdge.modificationType,
        ds.ResourceHumanAccessDriftEdge.identityId,
        ds.ResourceHumanAccessDriftEdge.name,
        ds.ResourceHumanAccessDriftEdge.isDeleted,
    )
def list_trivial_fields_ResourceNhiAccessDriftConnection(ds: DSLSchema):
    """ List all trivial fields of the ResourceNhiAccessDriftConnection type """
    return (
    )
def list_trivial_fields_ResourceNhiAccessDriftEdge(ds: DSLSchema):
    """ List all trivial fields of the ResourceNhiAccessDriftEdge type """
    return (
        ds.ResourceNhiAccessDriftEdge.modificationType,
        ds.ResourceNhiAccessDriftEdge.serviceIdentityId,
        ds.ResourceNhiAccessDriftEdge.username,
        ds.ResourceNhiAccessDriftEdge.isDeleted,
    )
def list_trivial_fields_ResourceAgentAccessDriftConnection(ds: DSLSchema):
    """ List all trivial fields of the ResourceAgentAccessDriftConnection type """
    return (
    )
def list_trivial_fields_ResourceAgentAccessDriftEdge(ds: DSLSchema):
    """ List all trivial fields of the ResourceAgentAccessDriftEdge type """
    return (
        ds.ResourceAgentAccessDriftEdge.modificationType,
        ds.ResourceAgentAccessDriftEdge.agentId,
        ds.ResourceAgentAccessDriftEdge.name,
    )
def list_trivial_fields_ResourceAccessDriftEdgeSummary(ds: DSLSchema):
    """ List all trivial fields of the ResourceAccessDriftEdgeSummary type """
    return (
        ds.ResourceAccessDriftEdgeSummary.addedCount,
        ds.ResourceAccessDriftEdgeSummary.removedCount,
    )
def list_trivial_fields_GroupMembershipAccessDrift(ds: DSLSchema):
    """ List all trivial fields of the GroupMembershipAccessDrift type """
    return (
        ds.GroupMembershipAccessDrift.humansAdded,
        ds.GroupMembershipAccessDrift.humansRemoved,
        ds.GroupMembershipAccessDrift.nhisAdded,
        ds.GroupMembershipAccessDrift.nhisRemoved,
        ds.GroupMembershipAccessDrift.groupsAdded,
        ds.GroupMembershipAccessDrift.groupsRemoved,
    )
def list_trivial_fields_GroupMembershipDriftSummary(ds: DSLSchema):
    """ List all trivial fields of the GroupMembershipDriftSummary type """
    return (
        ds.GroupMembershipDriftSummary.addedCount,
        ds.GroupMembershipDriftSummary.removedCount,
    )
def list_trivial_fields_GroupHumanMemberDriftConnection(ds: DSLSchema):
    """ List all trivial fields of the GroupHumanMemberDriftConnection type """
    return (
    )
def list_trivial_fields_GroupHumanMemberDriftEdge(ds: DSLSchema):
    """ List all trivial fields of the GroupHumanMemberDriftEdge type """
    return (
        ds.GroupHumanMemberDriftEdge.modificationType,
        ds.GroupHumanMemberDriftEdge.isDeleted,
    )
def list_trivial_fields_GroupNhiMemberDriftConnection(ds: DSLSchema):
    """ List all trivial fields of the GroupNhiMemberDriftConnection type """
    return (
    )
def list_trivial_fields_GroupNhiMemberDriftEdge(ds: DSLSchema):
    """ List all trivial fields of the GroupNhiMemberDriftEdge type """
    return (
        ds.GroupNhiMemberDriftEdge.modificationType,
        ds.GroupNhiMemberDriftEdge.isDeleted,
    )
def list_trivial_fields_GroupSubgroupDriftConnection(ds: DSLSchema):
    """ List all trivial fields of the GroupSubgroupDriftConnection type """
    return (
    )
def list_trivial_fields_GroupSubgroupDriftEdge(ds: DSLSchema):
    """ List all trivial fields of the GroupSubgroupDriftEdge type """
    return (
        ds.GroupSubgroupDriftEdge.modificationType,
        ds.GroupSubgroupDriftEdge.isDeleted,
    )
def list_trivial_fields_GroupDriftModificationData(ds: DSLSchema):
    """ List all trivial fields of the GroupDriftModificationData type """
    return (
        ds.GroupDriftModificationData.modificationType,
        ds.GroupDriftModificationData.isDeleted,
    )
def list_trivial_fields_HumanIdentityDriftModificationData(ds: DSLSchema):
    """ List all trivial fields of the HumanIdentityDriftModificationData type """
    return (
        ds.HumanIdentityDriftModificationData.modificationType,
        ds.HumanIdentityDriftModificationData.isDeleted,
        ds.HumanIdentityDriftModificationData.dimensionChangesSummary,
    )
def list_trivial_fields_HumanIdentityFieldDrift(ds: DSLSchema):
    """ List all trivial fields of the HumanIdentityFieldDrift type """
    return (
        ds.HumanIdentityFieldDrift.attributesRemoved,
    )
def list_trivial_fields_HumanAttributeEntry(ds: DSLSchema):
    """ List all trivial fields of the HumanAttributeEntry type """
    return (
        ds.HumanAttributeEntry.key,
        ds.HumanAttributeEntry.value,
    )
def list_trivial_fields_HumanAttributeChange(ds: DSLSchema):
    """ List all trivial fields of the HumanAttributeChange type """
    return (
        ds.HumanAttributeChange.key,
        ds.HumanAttributeChange.before,
        ds.HumanAttributeChange.after,
    )
def list_trivial_fields_HumanAttributesDriftSummary(ds: DSLSchema):
    """ List all trivial fields of the HumanAttributesDriftSummary type """
    return (
        ds.HumanAttributesDriftSummary.addedCount,
        ds.HumanAttributesDriftSummary.modifiedCount,
        ds.HumanAttributesDriftSummary.removedCount,
    )
def list_trivial_fields_RiskLevelChange(ds: DSLSchema):
    """ List all trivial fields of the RiskLevelChange type """
    return (
        ds.RiskLevelChange.before,
        ds.RiskLevelChange.after,
    )
def list_trivial_fields_IdentityStatusChange(ds: DSLSchema):
    """ List all trivial fields of the IdentityStatusChange type """
    return (
        ds.IdentityStatusChange.before,
        ds.IdentityStatusChange.after,
    )
def list_trivial_fields_InsightChange(ds: DSLSchema):
    """ List all trivial fields of the InsightChange type """
    return (
    )
def list_trivial_fields_HumanIdentityInsightSnapshot(ds: DSLSchema):
    """ List all trivial fields of the HumanIdentityInsightSnapshot type """
    return (
        ds.HumanIdentityInsightSnapshot.summary,
        ds.HumanIdentityInsightSnapshot.dataIssueIds,
    )
def list_trivial_fields_ServiceIdentityDriftModificationData(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentityDriftModificationData type """
    return (
        ds.ServiceIdentityDriftModificationData.modificationType,
        ds.ServiceIdentityDriftModificationData.isDeleted,
        ds.ServiceIdentityDriftModificationData.dimensionChangesSummary,
    )
def list_trivial_fields_ServiceIdentityFieldDrift(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentityFieldDrift type """
    return (
    )
def list_trivial_fields_ServiceIdentityInsightChange(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentityInsightChange type """
    return (
    )
def list_trivial_fields_ServiceIdentityStatusChange(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentityStatusChange type """
    return (
        ds.ServiceIdentityStatusChange.before,
        ds.ServiceIdentityStatusChange.after,
    )
def list_trivial_fields_ServiceIdentityTypeChange(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentityTypeChange type """
    return (
        ds.ServiceIdentityTypeChange.before,
        ds.ServiceIdentityTypeChange.after,
    )
def list_trivial_fields_ConfiguredAssignmentDriftModificationData(ds: DSLSchema):
    """ List all trivial fields of the ConfiguredAssignmentDriftModificationData type """
    return (
        ds.ConfiguredAssignmentDriftModificationData.modificationType,
        ds.ConfiguredAssignmentDriftModificationData.isDeleted,
        ds.ConfiguredAssignmentDriftModificationData.principalDeleted,
        ds.ConfiguredAssignmentDriftModificationData.roleDeleted,
        ds.ConfiguredAssignmentDriftModificationData.scopeDeleted,
        ds.ConfiguredAssignmentDriftModificationData.providerId,
        ds.ConfiguredAssignmentDriftModificationData.providerType,
    )
def list_trivial_fields_AgentDriftModificationData(ds: DSLSchema):
    """ List all trivial fields of the AgentDriftModificationData type """
    return (
        ds.AgentDriftModificationData.modificationType,
        ds.AgentDriftModificationData.isDeleted,
        ds.AgentDriftModificationData.dimensionChangesSummary,
    )
def list_trivial_fields_AgentFieldDrift(ds: DSLSchema):
    """ List all trivial fields of the AgentFieldDrift type """
    return (
    )
def list_trivial_fields_AgentModelChange(ds: DSLSchema):
    """ List all trivial fields of the AgentModelChange type """
    return (
    )
def list_trivial_fields_AgentLicenseTypeChange(ds: DSLSchema):
    """ List all trivial fields of the AgentLicenseTypeChange type """
    return (
        ds.AgentLicenseTypeChange.before,
        ds.AgentLicenseTypeChange.after,
    )
def list_trivial_fields_AgentUserRosterChange(ds: DSLSchema):
    """ List all trivial fields of the AgentUserRosterChange type """
    return (
    )
def list_trivial_fields_AgentDriftUser(ds: DSLSchema):
    """ List all trivial fields of the AgentDriftUser type """
    return (
        ds.AgentDriftUser.id,
        ds.AgentDriftUser.name,
        ds.AgentDriftUser.email,
    )
def list_trivial_fields_AccessKeyDriftModificationData(ds: DSLSchema):
    """ List all trivial fields of the AccessKeyDriftModificationData type """
    return (
        ds.AccessKeyDriftModificationData.modificationType,
        ds.AccessKeyDriftModificationData.isDeleted,
        ds.AccessKeyDriftModificationData.dimensionChangesSummary,
    )
def list_trivial_fields_AccessKeyFieldDrift(ds: DSLSchema):
    """ List all trivial fields of the AccessKeyFieldDrift type """
    return (
    )
def list_trivial_fields_AccessKeyStatusChange(ds: DSLSchema):
    """ List all trivial fields of the AccessKeyStatusChange type """
    return (
        ds.AccessKeyStatusChange.before,
        ds.AccessKeyStatusChange.after,
    )
def list_trivial_fields_AccessKeyDecommissioningChange(ds: DSLSchema):
    """ List all trivial fields of the AccessKeyDecommissioningChange type """
    return (
        ds.AccessKeyDecommissioningChange.before,
        ds.AccessKeyDecommissioningChange.after,
    )
def list_trivial_fields_AccessKeyInsightChange(ds: DSLSchema):
    """ List all trivial fields of the AccessKeyInsightChange type """
    return (
    )
def list_trivial_fields_AccessKeyRiskFactorChange(ds: DSLSchema):
    """ List all trivial fields of the AccessKeyRiskFactorChange type """
    return (
    )

# End of file: andromeda/nonpublic/graph/explorer_drifts_service.proto

# File: andromeda/nonpublic/graph/graph_hr_service.proto
def list_trivial_fields_HrIdentityInfo(ds: DSLSchema):
    """ List all trivial fields of the HrIdentityInfo type """
    return (
        ds.HrIdentityInfo.userId,
        ds.HrIdentityInfo.hrType,
        ds.HrIdentityInfo.hireDate,
        ds.HrIdentityInfo.terminationDate,
        ds.HrIdentityInfo.orgName,
        ds.HrIdentityInfo.managerName,
        ds.HrIdentityInfo.managerId,
        ds.HrIdentityInfo.city,
        ds.HrIdentityInfo.locationState,
        ds.HrIdentityInfo.country,
        ds.HrIdentityInfo.lastMoved,
        ds.HrIdentityInfo.positionTitle,
        ds.HrIdentityInfo.businessTitle,
        ds.HrIdentityInfo.department,
        ds.HrIdentityInfo.managerUuid,
    )
def list_trivial_user_fields_HrIdentityInfo(ds: DSLSchema):
    """ List trivial fields of the HrIdentityInfo type accessible to USER role """
    return (
        ds.HrIdentityInfo.userId,
        ds.HrIdentityInfo.hrType,
        ds.HrIdentityInfo.hireDate,
        ds.HrIdentityInfo.terminationDate,
        ds.HrIdentityInfo.orgName,
        ds.HrIdentityInfo.managerName,
        ds.HrIdentityInfo.managerId,
        ds.HrIdentityInfo.city,
        ds.HrIdentityInfo.locationState,
        ds.HrIdentityInfo.country,
        ds.HrIdentityInfo.lastMoved,
        ds.HrIdentityInfo.positionTitle,
        ds.HrIdentityInfo.businessTitle,
        ds.HrIdentityInfo.department,
        ds.HrIdentityInfo.managerUuid,
    )

# End of file: andromeda/nonpublic/graph/graph_hr_service.proto

# File: andromeda/nonpublic/graph/tag_service.proto
def list_trivial_fields_TagConnection(ds: DSLSchema):
    """ List all trivial fields of the TagConnection type """
    return (
    )
def list_trivial_fields_TagEdge(ds: DSLSchema):
    """ List all trivial fields of the TagEdge type """
    return (
    )
def list_trivial_fields_TagNode(ds: DSLSchema):
    """ List all trivial fields of the TagNode type """
    return (
        ds.TagNode.key,
        ds.TagNode.value,
        ds.TagNode.type,
    )
def list_trivial_user_fields_TagNode(ds: DSLSchema):
    """ List trivial fields of the TagNode type accessible to USER role """
    return (
        ds.TagNode.key,
        ds.TagNode.value,
        ds.TagNode.type,
    )
def list_trivial_fields_TagsSummary(ds: DSLSchema):
    """ List all trivial fields of the TagsSummary type """
    return (
    )
def list_trivial_fields_TagsGroupedByKey(ds: DSLSchema):
    """ List all trivial fields of the TagsGroupedByKey type """
    return (
        ds.TagsGroupedByKey.key,
        ds.TagsGroupedByKey.count,
    )
def list_trivial_user_fields_TagsGroupedByKey(ds: DSLSchema):
    """ List trivial fields of the TagsGroupedByKey type accessible to USER role """
    return (
        ds.TagsGroupedByKey.key,
        ds.TagsGroupedByKey.count,
    )
def list_trivial_fields_TagsGroupedByKeyValue(ds: DSLSchema):
    """ List all trivial fields of the TagsGroupedByKeyValue type """
    return (
        ds.TagsGroupedByKeyValue.key,
        ds.TagsGroupedByKeyValue.value,
        ds.TagsGroupedByKeyValue.count,
    )
def list_trivial_user_fields_TagsGroupedByKeyValue(ds: DSLSchema):
    """ List trivial fields of the TagsGroupedByKeyValue type accessible to USER role """
    return (
        ds.TagsGroupedByKeyValue.key,
        ds.TagsGroupedByKeyValue.value,
        ds.TagsGroupedByKeyValue.count,
    )

# End of file: andromeda/nonpublic/graph/tag_service.proto

# File: andromeda/nonpublic/graph/integration_service.proto
def list_trivial_fields_IntegrationsConnection(ds: DSLSchema):
    """ List all trivial fields of the IntegrationsConnection type """
    return (
    )
def list_trivial_fields_IntegrationEdge(ds: DSLSchema):
    """ List all trivial fields of the IntegrationEdge type """
    return (
    )
def list_trivial_fields_Integration(ds: DSLSchema):
    """ List all trivial fields of the Integration type """
    return (
        ds.Integration.id,
        ds.Integration.name,
        ds.Integration.category,
        ds.Integration.type,
        ds.Integration.description,
    )

# End of file: andromeda/nonpublic/graph/integration_service.proto

# File: andromeda/nonpublic/graph/tool_application_gateway_bypass_service.proto
def list_trivial_fields_ToolApplicationGatewayBypassSummariesResponse(ds: DSLSchema):
    """ List all trivial fields of the ToolApplicationGatewayBypassSummariesResponse type """
    return (
        ds.ToolApplicationGatewayBypassSummariesResponse.windowStart,
    )
def list_trivial_fields_ToolApplicationGatewayBypassResponse(ds: DSLSchema):
    """ List all trivial fields of the ToolApplicationGatewayBypassResponse type """
    return (
        ds.ToolApplicationGatewayBypassResponse.windowStart,
        ds.ToolApplicationGatewayBypassResponse.acceptanceDays,
        ds.ToolApplicationGatewayBypassResponse.detectionDisabled,
        ds.ToolApplicationGatewayBypassResponse.profileId,
        ds.ToolApplicationGatewayBypassResponse.profileName,
    )
def list_trivial_fields_ToolApplicationGatewayBypassAgent(ds: DSLSchema):
    """ List all trivial fields of the ToolApplicationGatewayBypassAgent type """
    return (
        ds.ToolApplicationGatewayBypassAgent.agentKey,
        ds.ToolApplicationGatewayBypassAgent.agentId,
        ds.ToolApplicationGatewayBypassAgent.agentName,
        ds.ToolApplicationGatewayBypassAgent.state,
        ds.ToolApplicationGatewayBypassAgent.acceptanceExpired,
        ds.ToolApplicationGatewayBypassAgent.callCount,
        ds.ToolApplicationGatewayBypassAgent.lastDirectCallAt,
        ds.ToolApplicationGatewayBypassAgent.acceptedAt,
        ds.ToolApplicationGatewayBypassAgent.acceptedBy,
        ds.ToolApplicationGatewayBypassAgent.expiresAt,
    )
def list_trivial_fields_ToolApplicationGatewayBypassSummary(ds: DSLSchema):
    """ List all trivial fields of the ToolApplicationGatewayBypassSummary type """
    return (
        ds.ToolApplicationGatewayBypassSummary.applicationId,
        ds.ToolApplicationGatewayBypassSummary.serverUrl,
        ds.ToolApplicationGatewayBypassSummary.connectorApplicationId,
        ds.ToolApplicationGatewayBypassSummary.connectorApplicationName,
        ds.ToolApplicationGatewayBypassSummary.callCount,
        ds.ToolApplicationGatewayBypassSummary.distinctAgents,
        ds.ToolApplicationGatewayBypassSummary.distinctUsers,
        ds.ToolApplicationGatewayBypassSummary.distinctTools,
        ds.ToolApplicationGatewayBypassSummary.firstSeen,
        ds.ToolApplicationGatewayBypassSummary.lastSeen,
        ds.ToolApplicationGatewayBypassSummary.status,
        ds.ToolApplicationGatewayBypassSummary.openAgents,
        ds.ToolApplicationGatewayBypassSummary.acceptedAgents,
        ds.ToolApplicationGatewayBypassSummary.acceptedUntil,
    )
def list_trivial_fields_ToolApplicationGatewayBypassTool(ds: DSLSchema):
    """ List all trivial fields of the ToolApplicationGatewayBypassTool type """
    return (
        ds.ToolApplicationGatewayBypassTool.toolName,
        ds.ToolApplicationGatewayBypassTool.callCount,
        ds.ToolApplicationGatewayBypassTool.lastSeen,
    )
def list_trivial_fields_ToolApplicationGatewayBypassCall(ds: DSLSchema):
    """ List all trivial fields of the ToolApplicationGatewayBypassCall type """
    return (
        ds.ToolApplicationGatewayBypassCall.timestamp,
        ds.ToolApplicationGatewayBypassCall.toolName,
        ds.ToolApplicationGatewayBypassCall.agentId,
        ds.ToolApplicationGatewayBypassCall.agentName,
        ds.ToolApplicationGatewayBypassCall.agentExternalId,
        ds.ToolApplicationGatewayBypassCall.userId,
        ds.ToolApplicationGatewayBypassCall.user,
        ds.ToolApplicationGatewayBypassCall.providerId,
        ds.ToolApplicationGatewayBypassCall.platformApp,
    )

# End of file: andromeda/nonpublic/graph/tool_application_gateway_bypass_service.proto

# File: andromeda/nonpublic/graph/agent_behavior.proto
def list_trivial_fields_AgentApplicationUsage(ds: DSLSchema):
    """ List all trivial fields of the AgentApplicationUsage type """
    return (
        ds.AgentApplicationUsage.applicationId,
        ds.AgentApplicationUsage.applicationSlug,
        ds.AgentApplicationUsage.applicationName,
        ds.AgentApplicationUsage.callCount,
        ds.AgentApplicationUsage.lastUsed,
    )
def list_trivial_fields_AgentTopApplications(ds: DSLSchema):
    """ List all trivial fields of the AgentTopApplications type """
    return (
    )
def list_trivial_fields_AgentToolUsage(ds: DSLSchema):
    """ List all trivial fields of the AgentToolUsage type """
    return (
        ds.AgentToolUsage.toolName,
        ds.AgentToolUsage.applicationSlug,
        ds.AgentToolUsage.applicationName,
        ds.AgentToolUsage.callCount,
        ds.AgentToolUsage.lastUsed,
    )
def list_trivial_fields_AgentTopTools(ds: DSLSchema):
    """ List all trivial fields of the AgentTopTools type """
    return (
    )
def list_trivial_fields_AgentUserUsage(ds: DSLSchema):
    """ List all trivial fields of the AgentUserUsage type """
    return (
        ds.AgentUserUsage.delegatorSubject,
        ds.AgentUserUsage.callCount,
        ds.AgentUserUsage.lastUsed,
        ds.AgentUserUsage.userId,
    )
def list_trivial_fields_AgentTopUsers(ds: DSLSchema):
    """ List all trivial fields of the AgentTopUsers type """
    return (
    )
def list_trivial_fields_AgentActivityWindow(ds: DSLSchema):
    """ List all trivial fields of the AgentActivityWindow type """
    return (
        ds.AgentActivityWindow.hourOfDay,
        ds.AgentActivityWindow.callCount,
    )
def list_trivial_fields_AgentActivityWindows(ds: DSLSchema):
    """ List all trivial fields of the AgentActivityWindows type """
    return (
        ds.AgentActivityWindows.peakHours,
    )
def list_trivial_fields_AgentToolCallStats(ds: DSLSchema):
    """ List all trivial fields of the AgentToolCallStats type """
    return (
        ds.AgentToolCallStats.totalCalls,
        ds.AgentToolCallStats.successCount,
        ds.AgentToolCallStats.deniedCount,
        ds.AgentToolCallStats.stepUpCount,
        ds.AgentToolCallStats.errorCount,
        ds.AgentToolCallStats.successRate,
        ds.AgentToolCallStats.humanRate,
        ds.AgentToolCallStats.knownToolsCount,
        ds.AgentToolCallStats.knownApplicationsCount,
        ds.AgentToolCallStats.latencyP95Ms,
        ds.AgentToolCallStats.latencyP99Ms,
        ds.AgentToolCallStats.hourlyCallP95,
        ds.AgentToolCallStats.dailyCallP95,
        ds.AgentToolCallStats.firstSeen,
        ds.AgentToolCallStats.lastSeen,
    )
def list_trivial_fields_AgentToolCallSequence(ds: DSLSchema):
    """ List all trivial fields of the AgentToolCallSequence type """
    return (
        ds.AgentToolCallSequence.fromTool,
        ds.AgentToolCallSequence.toTool,
        ds.AgentToolCallSequence.count,
    )
def list_trivial_fields_AgentToolCallSequences(ds: DSLSchema):
    """ List all trivial fields of the AgentToolCallSequences type """
    return (
    )
def list_trivial_fields_AgentDelegatorUsageSummary(ds: DSLSchema):
    """ List all trivial fields of the AgentDelegatorUsageSummary type """
    return (
        ds.AgentDelegatorUsageSummary.notUsingDelegators,
        ds.AgentDelegatorUsageSummary.entitledCount,
        ds.AgentDelegatorUsageSummary.usingCount,
        ds.AgentDelegatorUsageSummary.notUsingCount,
    )
def list_trivial_fields_AgentBehaviorState(ds: DSLSchema):
    """ List all trivial fields of the AgentBehaviorState type """
    return (
        ds.AgentBehaviorState.stage,
        ds.AgentBehaviorState.enrolled,
        ds.AgentBehaviorState.broadGrantId,
        ds.AgentBehaviorState.callCount,
        ds.AgentBehaviorState.firstSeen,
        ds.AgentBehaviorState.windowDays,
        ds.AgentBehaviorState.minCalls,
        ds.AgentBehaviorState.ready,
        ds.AgentBehaviorState.activeDays,
        ds.AgentBehaviorState.minActiveDays,
    )
def list_trivial_fields_AgentEnvelopeUserTool(ds: DSLSchema):
    """ List all trivial fields of the AgentEnvelopeUserTool type """
    return (
        ds.AgentEnvelopeUserTool.delegatorSubject,
        ds.AgentEnvelopeUserTool.allowCalls,
        ds.AgentEnvelopeUserTool.activeDays,
        ds.AgentEnvelopeUserTool.inEnvelope,
    )
def list_trivial_fields_AgentEnvelopeTool(ds: DSLSchema):
    """ List all trivial fields of the AgentEnvelopeTool type """
    return (
        ds.AgentEnvelopeTool.toolName,
        ds.AgentEnvelopeTool.applicationSlug,
        ds.AgentEnvelopeTool.applicationName,
        ds.AgentEnvelopeTool.allowCalls,
        ds.AgentEnvelopeTool.activeDays,
        ds.AgentEnvelopeTool.distinctUsers,
        ds.AgentEnvelopeTool.inEnvelope,
        ds.AgentEnvelopeTool.lastUsed,
    )
def list_trivial_fields_AgentEnvelopeTuningPoint(ds: DSLSchema):
    """ List all trivial fields of the AgentEnvelopeTuningPoint type """
    return (
        ds.AgentEnvelopeTuningPoint.minActiveDays,
        ds.AgentEnvelopeTuningPoint.inEnvelopeToolCount,
        ds.AgentEnvelopeTuningPoint.stepUpRate,
    )
def list_trivial_fields_AgentToolEnvelope(ds: DSLSchema):
    """ List all trivial fields of the AgentToolEnvelope type """
    return (
        ds.AgentToolEnvelope.windowDays,
        ds.AgentToolEnvelope.minCalls,
        ds.AgentToolEnvelope.minActiveDays,
        ds.AgentToolEnvelope.totalAllowCalls,
        ds.AgentToolEnvelope.inEnvelopeCalls,
        ds.AgentToolEnvelope.stepUpCalls,
        ds.AgentToolEnvelope.stepUpRate,
        ds.AgentToolEnvelope.inEnvelopeToolCount,
        ds.AgentToolEnvelope.outOfEnvelopeToolCount,
    )
def list_trivial_fields_AgentBehaviorDimension(ds: DSLSchema):
    """ List all trivial fields of the AgentBehaviorDimension type """
    return (
        ds.AgentBehaviorDimension.dimension,
        ds.AgentBehaviorDimension.stage,
        ds.AgentBehaviorDimension.ready,
        ds.AgentBehaviorDimension.observedCount,
        ds.AgentBehaviorDimension.minRequired,
        ds.AgentBehaviorDimension.detail,
        ds.AgentBehaviorDimension.boundary,
    )
def list_trivial_fields_AgentDimensionBoundary(ds: DSLSchema):
    """ List all trivial fields of the AgentDimensionBoundary type """
    return (
        ds.AgentDimensionBoundary.hourlyCallCeiling,
        ds.AgentDimensionBoundary.dailyCallCeiling,
        ds.AgentDimensionBoundary.allowedToolCount,
        ds.AgentDimensionBoundary.totalToolCount,
        ds.AgentDimensionBoundary.activeHourStart,
        ds.AgentDimensionBoundary.activeHourEnd,
        ds.AgentDimensionBoundary.aroundTheClock,
        ds.AgentDimensionBoundary.knownDelegatorCount,
    )
def list_trivial_fields_AgentUserBehavior(ds: DSLSchema):
    """ List all trivial fields of the AgentUserBehavior type """
    return (
        ds.AgentUserBehavior.delegatorSubject,
        ds.AgentUserBehavior.callCount,
        ds.AgentUserBehavior.distinctTools,
        ds.AgentUserBehavior.lastUsed,
        ds.AgentUserBehavior.usageTier,
        ds.AgentUserBehavior.isOutlier,
    )
def list_trivial_fields_AgentUserBehaviorCohort(ds: DSLSchema):
    """ List all trivial fields of the AgentUserBehaviorCohort type """
    return (
        ds.AgentUserBehaviorCohort.qualified,
        ds.AgentUserBehaviorCohort.gatingStage,
        ds.AgentUserBehaviorCohort.userCount,
    )
def list_trivial_fields_AgentBehaviorProfileState(ds: DSLSchema):
    """ List all trivial fields of the AgentBehaviorProfileState type """
    return (
        ds.AgentBehaviorProfileState.windowDays,
        ds.AgentBehaviorProfileState.overallStage,
    )

# End of file: andromeda/nonpublic/graph/agent_behavior.proto

# File: andromeda/nonpublic/graph/resource_service.proto
def list_trivial_fields_ResourceConnection(ds: DSLSchema):
    """ List all trivial fields of the ResourceConnection type """
    return (
    )
def list_trivial_fields_ResourceEdge(ds: DSLSchema):
    """ List all trivial fields of the ResourceEdge type """
    return (
    )
def list_trivial_fields_Resource(ds: DSLSchema):
    """ List all trivial fields of the Resource type """
    return (
        ds.Resource.id,
        ds.Resource.externalId,
        ds.Resource.name,
        ds.Resource.serviceType,
        ds.Resource.type,
        ds.Resource.resourceCategory,
        ds.Resource.externalResourceServiceInstanceType,
        ds.Resource.providerId,
        ds.Resource.providerName,
        ds.Resource.providerType,
        ds.Resource.region,
        ds.Resource.createdTimestamp,
        ds.Resource.accessibility,
        ds.Resource.implicitlyDiscovered,
        ds.Resource.humanUserCount,
        ds.Resource.nonHumanUserCount,
        ds.Resource.humanUserIds,
        ds.Resource.nonHumanUserIds,
        ds.Resource.humanIdentitiesCount,
        ds.Resource.serviceIdentitiesCount,
        ds.Resource.humanIdentityIds,
        ds.Resource.serviceIdentityIds,
        ds.Resource.accessLevels,
        ds.Resource.accessLevelCount,
        ds.Resource.updatedAt,
        ds.Resource.originCreatedAt,
        ds.Resource.originUpdatedAt,
        ds.Resource.ownerIdentityIds,
        ds.Resource.custodianIdentityIds,
    )
def list_trivial_user_fields_Resource(ds: DSLSchema):
    """ List trivial fields of the Resource type accessible to USER role """
    return (
        ds.Resource.id,
        ds.Resource.externalId,
        ds.Resource.name,
        ds.Resource.type,
        ds.Resource.providerId,
        ds.Resource.region,
        ds.Resource.createdTimestamp,
        ds.Resource.accessibility,
        ds.Resource.accessLevels,
        ds.Resource.accessLevelCount,
    )
def list_trivial_fields_ResourceOpsInsightData(ds: DSLSchema):
    """ List all trivial fields of the ResourceOpsInsightData type """
    return (
        ds.ResourceOpsInsightData.type,
        ds.ResourceOpsInsightData.level,
        ds.ResourceOpsInsightData.isAccepted,
    )
def list_trivial_user_fields_ResourceOpsInsightData(ds: DSLSchema):
    """ List trivial fields of the ResourceOpsInsightData type accessible to USER role """
    return (
        ds.ResourceOpsInsightData.type,
        ds.ResourceOpsInsightData.level,
        ds.ResourceOpsInsightData.isAccepted,
    )
def list_trivial_fields_ResourceIdentitiesConnection(ds: DSLSchema):
    """ List all trivial fields of the ResourceIdentitiesConnection type """
    return (
    )
def list_trivial_fields_ResourceIdentityEdge(ds: DSLSchema):
    """ List all trivial fields of the ResourceIdentityEdge type """
    return (
    )
def list_trivial_fields_ResourceServiceIdentitiesConnection(ds: DSLSchema):
    """ List all trivial fields of the ResourceServiceIdentitiesConnection type """
    return (
    )
def list_trivial_fields_ResourceServiceIdentityEdge(ds: DSLSchema):
    """ List all trivial fields of the ResourceServiceIdentityEdge type """
    return (
        ds.ResourceServiceIdentityEdge.node,
    )
def list_trivial_user_fields_ResourceServiceIdentityEdge(ds: DSLSchema):
    """ List trivial fields of the ResourceServiceIdentityEdge type accessible to USER role """
    return (
        ds.ResourceServiceIdentityEdge.node,
    )
def list_trivial_fields_ResourcePrincipalAccessGraph(ds: DSLSchema):
    """ List all trivial fields of the ResourcePrincipalAccessGraph type """
    return (
        ds.ResourcePrincipalAccessGraph.resourceConnectedNodeIds,
    )
def list_trivial_user_fields_ResourcePrincipalAccessGraph(ds: DSLSchema):
    """ List trivial fields of the ResourcePrincipalAccessGraph type accessible to USER role """
    return (
        ds.ResourcePrincipalAccessGraph.resourceConnectedNodeIds,
    )
def list_trivial_fields_ResourcePrincipalAccessGraphNode(ds: DSLSchema):
    """ List all trivial fields of the ResourcePrincipalAccessGraphNode type """
    return (
        ds.ResourcePrincipalAccessGraphNode.id,
        ds.ResourcePrincipalAccessGraphNode.data,
    )
def list_trivial_user_fields_ResourcePrincipalAccessGraphNode(ds: DSLSchema):
    """ List trivial fields of the ResourcePrincipalAccessGraphNode type accessible to USER role """
    return (
        ds.ResourcePrincipalAccessGraphNode.id,
        ds.ResourcePrincipalAccessGraphNode.data,
    )
def list_trivial_fields_ResourcePrincipalAccessGraphEdge(ds: DSLSchema):
    """ List all trivial fields of the ResourcePrincipalAccessGraphEdge type """
    return (
        ds.ResourcePrincipalAccessGraphEdge.sourceId,
        ds.ResourcePrincipalAccessGraphEdge.destinationId,
    )
def list_trivial_user_fields_ResourcePrincipalAccessGraphEdge(ds: DSLSchema):
    """ List trivial fields of the ResourcePrincipalAccessGraphEdge type accessible to USER role """
    return (
        ds.ResourcePrincipalAccessGraphEdge.sourceId,
        ds.ResourcePrincipalAccessGraphEdge.destinationId,
    )
def list_trivial_fields_ResourceConfiguredAssignmentPrincipalConnection(ds: DSLSchema):
    """ List all trivial fields of the ResourceConfiguredAssignmentPrincipalConnection type """
    return (
    )
def list_trivial_fields_ResourceConfiguredAssignmentPrincipalEdge(ds: DSLSchema):
    """ List all trivial fields of the ResourceConfiguredAssignmentPrincipalEdge type """
    return (
    )
def list_trivial_fields_Principal(ds: DSLSchema):
    """ List all trivial fields of the Principal type """
    return (
        ds.Principal.principalType,
        ds.Principal.principalId,
        ds.Principal.principalName,
    )
def list_trivial_user_fields_Principal(ds: DSLSchema):
    """ List trivial fields of the Principal type accessible to USER role """
    return (
        ds.Principal.principalType,
        ds.Principal.principalId,
        ds.Principal.principalName,
    )
def list_trivial_fields_ResourceConfiguredAssignmentConnection(ds: DSLSchema):
    """ List all trivial fields of the ResourceConfiguredAssignmentConnection type """
    return (
    )
def list_trivial_fields_ResourceConfiguredAssignmentEdge(ds: DSLSchema):
    """ List all trivial fields of the ResourceConfiguredAssignmentEdge type """
    return (
        ds.ResourceConfiguredAssignmentEdge.node,
    )
def list_trivial_user_fields_ResourceConfiguredAssignmentEdge(ds: DSLSchema):
    """ List trivial fields of the ResourceConfiguredAssignmentEdge type accessible to USER role """
    return (
        ds.ResourceConfiguredAssignmentEdge.node,
    )
def list_trivial_fields_ConfiguredAssignmentResourceData(ds: DSLSchema):
    """ List all trivial fields of the ConfiguredAssignmentResourceData type """
    return (
        ds.ConfiguredAssignmentResourceData.accessLevelCount,
        ds.ConfiguredAssignmentResourceData.accessLevels,
    )
def list_trivial_user_fields_ConfiguredAssignmentResourceData(ds: DSLSchema):
    """ List trivial fields of the ConfiguredAssignmentResourceData type accessible to USER role """
    return (
        ds.ConfiguredAssignmentResourceData.accessLevelCount,
        ds.ConfiguredAssignmentResourceData.accessLevels,
    )
def list_trivial_fields_ResourceRoleAssignmentsConnection(ds: DSLSchema):
    """ List all trivial fields of the ResourceRoleAssignmentsConnection type """
    return (
    )
def list_trivial_fields_ResourceRoleAssignmentEdge(ds: DSLSchema):
    """ List all trivial fields of the ResourceRoleAssignmentEdge type """
    return (
    )
def list_trivial_fields_ResourceRoleAssignment(ds: DSLSchema):
    """ List all trivial fields of the ResourceRoleAssignment type """
    return (
        ds.ResourceRoleAssignment.roleId,
        ds.ResourceRoleAssignment.roleName,
        ds.ResourceRoleAssignment.roleType,
        ds.ResourceRoleAssignment.roleAssignmentType,
        ds.ResourceRoleAssignment.matchTypes,
    )
def list_trivial_fields_ResourcesSummary(ds: DSLSchema):
    """ List all trivial fields of the ResourcesSummary type """
    return (
    )
def list_trivial_fields_ResourcesGroupedByType(ds: DSLSchema):
    """ List all trivial fields of the ResourcesGroupedByType type """
    return (
        ds.ResourcesGroupedByType.type,
        ds.ResourcesGroupedByType.count,
    )
def list_trivial_fields_ResourcesGroupedByServiceType(ds: DSLSchema):
    """ List all trivial fields of the ResourcesGroupedByServiceType type """
    return (
        ds.ResourcesGroupedByServiceType.serviceType,
        ds.ResourcesGroupedByServiceType.count,
    )
def list_trivial_fields_ResourcesGroupedByCategory(ds: DSLSchema):
    """ List all trivial fields of the ResourcesGroupedByCategory type """
    return (
        ds.ResourcesGroupedByCategory.category,
        ds.ResourcesGroupedByCategory.count,
    )

# End of file: andromeda/nonpublic/graph/resource_service.proto

# File: andromeda/nonpublic/graph/tool_application.proto
def list_trivial_fields_ToolApplication(ds: DSLSchema):
    """ List all trivial fields of the ToolApplication type """
    return (
        ds.ToolApplication.id,
        ds.ToolApplication.name,
        ds.ToolApplication.externalId,
        ds.ToolApplication.criticality,
        ds.ToolApplication.computedCriticality,
        ds.ToolApplication.toolType,
        ds.ToolApplication.provenance,
        ds.ToolApplication.origin,
        ds.ToolApplication.discoverySources,
        ds.ToolApplication.transports,
        ds.ToolApplication.applicationUnused,
        ds.ToolApplication.applicationLastUsedAt,
        ds.ToolApplication.equivalentOnboardedApplicationId,
        ds.ToolApplication.equivalentOnboardedApplicationName,
        ds.ToolApplication.equivalentMatchSource,
    )
def list_trivial_user_fields_ToolApplication(ds: DSLSchema):
    """ List trivial fields of the ToolApplication type accessible to USER role """
    return (
        ds.ToolApplication.id,
        ds.ToolApplication.name,
        ds.ToolApplication.toolType,
        ds.ToolApplication.origin,
        ds.ToolApplication.discoverySources,
        ds.ToolApplication.transports,
        ds.ToolApplication.equivalentOnboardedApplicationId,
        ds.ToolApplication.equivalentOnboardedApplicationName,
        ds.ToolApplication.equivalentMatchSource,
    )
def list_trivial_fields_ToolApplicationLinkedInventoryProvider(ds: DSLSchema):
    """ List all trivial fields of the ToolApplicationLinkedInventoryProvider type """
    return (
        ds.ToolApplicationLinkedInventoryProvider.providerId,
        ds.ToolApplicationLinkedInventoryProvider.providerName,
        ds.ToolApplicationLinkedInventoryProvider.providerType,
        ds.ToolApplicationLinkedInventoryProvider.linkedBy,
        ds.ToolApplicationLinkedInventoryProvider.linkedAt,
    )
def list_trivial_user_fields_ToolApplicationLinkedInventoryProvider(ds: DSLSchema):
    """ List trivial fields of the ToolApplicationLinkedInventoryProvider type accessible to USER role """
    return (
        ds.ToolApplicationLinkedInventoryProvider.providerId,
        ds.ToolApplicationLinkedInventoryProvider.providerName,
        ds.ToolApplicationLinkedInventoryProvider.providerType,
        ds.ToolApplicationLinkedInventoryProvider.linkedBy,
        ds.ToolApplicationLinkedInventoryProvider.linkedAt,
    )
def list_trivial_fields_ToolApplicationAgentAccessSummary(ds: DSLSchema):
    """ List all trivial fields of the ToolApplicationAgentAccessSummary type """
    return (
        ds.ToolApplicationAgentAccessSummary.numAgents,
        ds.ToolApplicationAgentAccessSummary.numActiveAgents,
        ds.ToolApplicationAgentAccessSummary.numAgentInstances,
        ds.ToolApplicationAgentAccessSummary.numConnectors,
        ds.ToolApplicationAgentAccessSummary.numSharedCredentials,
        ds.ToolApplicationAgentAccessSummary.numRoles,
        ds.ToolApplicationAgentAccessSummary.maxBlastRisk,
        ds.ToolApplicationAgentAccessSummary.maxRiskLevel,
        ds.ToolApplicationAgentAccessSummary.numGatewayGovernedConnectors,
        ds.ToolApplicationAgentAccessSummary.numPlatformDiscoveredConnectors,
        ds.ToolApplicationAgentAccessSummary.numAgentsWithBypassableGovernance,
    )
def list_trivial_user_fields_ToolApplicationAgentAccessSummary(ds: DSLSchema):
    """ List trivial fields of the ToolApplicationAgentAccessSummary type accessible to USER role """
    return (
        ds.ToolApplicationAgentAccessSummary.numAgents,
        ds.ToolApplicationAgentAccessSummary.numActiveAgents,
        ds.ToolApplicationAgentAccessSummary.numAgentInstances,
        ds.ToolApplicationAgentAccessSummary.numConnectors,
        ds.ToolApplicationAgentAccessSummary.numSharedCredentials,
        ds.ToolApplicationAgentAccessSummary.numRoles,
        ds.ToolApplicationAgentAccessSummary.maxBlastRisk,
        ds.ToolApplicationAgentAccessSummary.maxRiskLevel,
        ds.ToolApplicationAgentAccessSummary.numGatewayGovernedConnectors,
        ds.ToolApplicationAgentAccessSummary.numPlatformDiscoveredConnectors,
        ds.ToolApplicationAgentAccessSummary.numAgentsWithBypassableGovernance,
    )
def list_trivial_fields_AgentToAgentGatewayEndpoint(ds: DSLSchema):
    """ List all trivial fields of the AgentToAgentGatewayEndpoint type """
    return (
        ds.AgentToAgentGatewayEndpoint.gatewayId,
        ds.AgentToAgentGatewayEndpoint.gatewayName,
        ds.AgentToAgentGatewayEndpoint.endpointUrl,
        ds.AgentToAgentGatewayEndpoint.cardUrl,
    )
def list_trivial_user_fields_AgentToAgentGatewayEndpoint(ds: DSLSchema):
    """ List trivial fields of the AgentToAgentGatewayEndpoint type accessible to USER role """
    return (
        ds.AgentToAgentGatewayEndpoint.gatewayId,
        ds.AgentToAgentGatewayEndpoint.gatewayName,
        ds.AgentToAgentGatewayEndpoint.endpointUrl,
        ds.AgentToAgentGatewayEndpoint.cardUrl,
    )
def list_trivial_fields_ToolApplicationsConnection(ds: DSLSchema):
    """ List all trivial fields of the ToolApplicationsConnection type """
    return (
    )
def list_trivial_fields_ToolApplicationEdge(ds: DSLSchema):
    """ List all trivial fields of the ToolApplicationEdge type """
    return (
    )
def list_trivial_fields_ToolApplicationAllowedTool(ds: DSLSchema):
    """ List all trivial fields of the ToolApplicationAllowedTool type """
    return (
        ds.ToolApplicationAllowedTool.id,
        ds.ToolApplicationAllowedTool.applicationId,
        ds.ToolApplicationAllowedTool.applicationName,
        ds.ToolApplicationAllowedTool.name,
        ds.ToolApplicationAllowedTool.description,
        ds.ToolApplicationAllowedTool.inputSchema,
        ds.ToolApplicationAllowedTool.riskLevel,
        ds.ToolApplicationAllowedTool.accessMode,
        ds.ToolApplicationAllowedTool.source,
        ds.ToolApplicationAllowedTool.lastUpdatedBy,
        ds.ToolApplicationAllowedTool.updatedAt,
        ds.ToolApplicationAllowedTool.effectCeiling,
    )
def list_trivial_user_fields_ToolApplicationAllowedTool(ds: DSLSchema):
    """ List trivial fields of the ToolApplicationAllowedTool type accessible to USER role """
    return (
        ds.ToolApplicationAllowedTool.id,
        ds.ToolApplicationAllowedTool.name,
        ds.ToolApplicationAllowedTool.description,
        ds.ToolApplicationAllowedTool.riskLevel,
        ds.ToolApplicationAllowedTool.accessMode,
        ds.ToolApplicationAllowedTool.effectCeiling,
    )
def list_trivial_fields_ToolApplicationAllowedToolEdge(ds: DSLSchema):
    """ List all trivial fields of the ToolApplicationAllowedToolEdge type """
    return (
    )
def list_trivial_fields_ToolApplicationAllowedToolsConnection(ds: DSLSchema):
    """ List all trivial fields of the ToolApplicationAllowedToolsConnection type """
    return (
    )
def list_trivial_fields_ToolApplicationDiscoveredTool(ds: DSLSchema):
    """ List all trivial fields of the ToolApplicationDiscoveredTool type """
    return (
        ds.ToolApplicationDiscoveredTool.name,
        ds.ToolApplicationDiscoveredTool.accessLevel,
        ds.ToolApplicationDiscoveredTool.riskLevel,
        ds.ToolApplicationDiscoveredTool.numAgents,
    )
def list_trivial_user_fields_ToolApplicationDiscoveredTool(ds: DSLSchema):
    """ List trivial fields of the ToolApplicationDiscoveredTool type accessible to USER role """
    return (
        ds.ToolApplicationDiscoveredTool.name,
        ds.ToolApplicationDiscoveredTool.accessLevel,
        ds.ToolApplicationDiscoveredTool.riskLevel,
        ds.ToolApplicationDiscoveredTool.numAgents,
    )
def list_trivial_fields_ToolApplicationDiscoveredToolAgent(ds: DSLSchema):
    """ List all trivial fields of the ToolApplicationDiscoveredToolAgent type """
    return (
        ds.ToolApplicationDiscoveredToolAgent.id,
        ds.ToolApplicationDiscoveredToolAgent.name,
    )
def list_trivial_user_fields_ToolApplicationDiscoveredToolAgent(ds: DSLSchema):
    """ List trivial fields of the ToolApplicationDiscoveredToolAgent type accessible to USER role """
    return (
        ds.ToolApplicationDiscoveredToolAgent.id,
        ds.ToolApplicationDiscoveredToolAgent.name,
    )
def list_trivial_fields_ToolApplicationDiscoveredToolEdge(ds: DSLSchema):
    """ List all trivial fields of the ToolApplicationDiscoveredToolEdge type """
    return (
    )
def list_trivial_fields_ToolApplicationDiscoveredToolsConnection(ds: DSLSchema):
    """ List all trivial fields of the ToolApplicationDiscoveredToolsConnection type """
    return (
    )
def list_trivial_fields_ToolApplicationConnectionSummary(ds: DSLSchema):
    """ List all trivial fields of the ToolApplicationConnectionSummary type """
    return (
        ds.ToolApplicationConnectionSummary.id,
        ds.ToolApplicationConnectionSummary.name,
        ds.ToolApplicationConnectionSummary.description,
        ds.ToolApplicationConnectionSummary.authType,
        ds.ToolApplicationConnectionSummary.isDefault,
        ds.ToolApplicationConnectionSummary.isPerAgentNhi,
        ds.ToolApplicationConnectionSummary.origin,
    )
def list_trivial_user_fields_ToolApplicationConnectionSummary(ds: DSLSchema):
    """ List trivial fields of the ToolApplicationConnectionSummary type accessible to USER role """
    return (
        ds.ToolApplicationConnectionSummary.origin,
    )
def list_trivial_fields_ToolApplicationConnectionSummaryEdge(ds: DSLSchema):
    """ List all trivial fields of the ToolApplicationConnectionSummaryEdge type """
    return (
    )
def list_trivial_fields_ToolApplicationConnectionsConnection(ds: DSLSchema):
    """ List all trivial fields of the ToolApplicationConnectionsConnection type """
    return (
    )

# End of file: andromeda/nonpublic/graph/tool_application.proto

# File: andromeda/nonpublic/graph/distribution.proto
def list_trivial_fields_Linear(ds: DSLSchema):
    """ List all trivial fields of the Linear type """
    return (
        ds.Linear.numFiniteBuckets,
        ds.Linear.width,
        ds.Linear.offset,
    )
def list_trivial_user_fields_Linear(ds: DSLSchema):
    """ List trivial fields of the Linear type accessible to USER role """
    return (
        ds.Linear.numFiniteBuckets,
        ds.Linear.width,
        ds.Linear.offset,
    )
def list_trivial_fields_Exponential(ds: DSLSchema):
    """ List all trivial fields of the Exponential type """
    return (
        ds.Exponential.numFiniteBuckets,
        ds.Exponential.growthFactor,
        ds.Exponential.scale,
    )
def list_trivial_user_fields_Exponential(ds: DSLSchema):
    """ List trivial fields of the Exponential type accessible to USER role """
    return (
        ds.Exponential.numFiniteBuckets,
        ds.Exponential.growthFactor,
        ds.Exponential.scale,
    )
def list_trivial_fields_Explicit(ds: DSLSchema):
    """ List all trivial fields of the Explicit type """
    return (
        ds.Explicit.bounds,
    )
def list_trivial_user_fields_Explicit(ds: DSLSchema):
    """ List trivial fields of the Explicit type accessible to USER role """
    return (
        ds.Explicit.bounds,
    )
def list_trivial_fields_BucketOptions(ds: DSLSchema):
    """ List all trivial fields of the BucketOptions type """
    return (
    )
def list_trivial_fields_Distribution(ds: DSLSchema):
    """ List all trivial fields of the Distribution type """
    return (
        ds.Distribution.count,
        ds.Distribution.bucketCounts,
    )
def list_trivial_user_fields_Distribution(ds: DSLSchema):
    """ List trivial fields of the Distribution type accessible to USER role """
    return (
        ds.Distribution.count,
        ds.Distribution.bucketCounts,
    )
def list_trivial_fields_AgentsGroupedByCredentialMode(ds: DSLSchema):
    """ List all trivial fields of the AgentsGroupedByCredentialMode type """
    return (
        ds.AgentsGroupedByCredentialMode.credentialMode,
        ds.AgentsGroupedByCredentialMode.count,
    )
def list_trivial_fields_AgentApplicationsGroupedByCredentialPosture(ds: DSLSchema):
    """ List all trivial fields of the AgentApplicationsGroupedByCredentialPosture type """
    return (
        ds.AgentApplicationsGroupedByCredentialPosture.credentialPosture,
        ds.AgentApplicationsGroupedByCredentialPosture.count,
    )
def list_trivial_fields_AgentsGroupedByConnectionAuthType(ds: DSLSchema):
    """ List all trivial fields of the AgentsGroupedByConnectionAuthType type """
    return (
        ds.AgentsGroupedByConnectionAuthType.authType,
        ds.AgentsGroupedByConnectionAuthType.count,
    )
def list_trivial_fields_AgentsGroupedByConnectionStatus(ds: DSLSchema):
    """ List all trivial fields of the AgentsGroupedByConnectionStatus type """
    return (
        ds.AgentsGroupedByConnectionStatus.status,
        ds.AgentsGroupedByConnectionStatus.count,
    )

# End of file: andromeda/nonpublic/graph/distribution.proto

# File: andromeda/nonpublic/graph/delegated_access.proto
def list_trivial_fields_DelegatedApp(ds: DSLSchema):
    """ List all trivial fields of the DelegatedApp type """
    return (
        ds.DelegatedApp.id,
        ds.DelegatedApp.name,
        ds.DelegatedApp.clientId,
        ds.DelegatedApp.providerId,
        ds.DelegatedApp.providerType,
        ds.DelegatedApp.hasTenantWideConsent,
        ds.DelegatedApp.numUsers,
        ds.DelegatedApp.numLeftUsers,
        ds.DelegatedApp.numGrants,
        ds.DelegatedApp.scopes,
        ds.DelegatedApp.resourceNames,
        ds.DelegatedApp.numStaleUsers,
        ds.DelegatedApp.idpApplicationId,
        ds.DelegatedApp.idpApplicationName,
        ds.DelegatedApp.serviceIdentityId,
        ds.DelegatedApp.serviceIdentityName,
        ds.DelegatedApp.kind,
    )
def list_trivial_fields_DelegatedAppGrant(ds: DSLSchema):
    """ List all trivial fields of the DelegatedAppGrant type """
    return (
        ds.DelegatedAppGrant.id,
        ds.DelegatedAppGrant.tenantWide,
        ds.DelegatedAppGrant.userId,
        ds.DelegatedAppGrant.userName,
        ds.DelegatedAppGrant.userPrincipalName,
        ds.DelegatedAppGrant.userState,
        ds.DelegatedAppGrant.scopes,
        ds.DelegatedAppGrant.resourceName,
        ds.DelegatedAppGrant.appId,
        ds.DelegatedAppGrant.appName,
        ds.DelegatedAppGrant.clientId,
        ds.DelegatedAppGrant.providerId,
        ds.DelegatedAppGrant.providerType,
        ds.DelegatedAppGrant.identityId,
        ds.DelegatedAppGrant.identityName,
        ds.DelegatedAppGrant.identityStale,
        ds.DelegatedAppGrant.userLeft,
    )
def list_trivial_fields_DelegatedAppEdge(ds: DSLSchema):
    """ List all trivial fields of the DelegatedAppEdge type """
    return (
    )
def list_trivial_fields_DelegatedAppsConnection(ds: DSLSchema):
    """ List all trivial fields of the DelegatedAppsConnection type """
    return (
    )
def list_trivial_fields_DelegatedAppGrantEdge(ds: DSLSchema):
    """ List all trivial fields of the DelegatedAppGrantEdge type """
    return (
    )
def list_trivial_fields_DelegatedAppGrantsConnection(ds: DSLSchema):
    """ List all trivial fields of the DelegatedAppGrantsConnection type """
    return (
    )
def list_trivial_fields_DelegatedAccessGrantsConnection(ds: DSLSchema):
    """ List all trivial fields of the DelegatedAccessGrantsConnection type """
    return (
    )

# End of file: andromeda/nonpublic/graph/delegated_access.proto

# File: andromeda/nonpublic/graph/metrics_service.proto
def list_trivial_fields_MetricsCollection(ds: DSLSchema):
    """ List all trivial fields of the MetricsCollection type """
    return (
    )
def list_trivial_fields_MetricsConnection(ds: DSLSchema):
    """ List all trivial fields of the MetricsConnection type """
    return (
    )
def list_trivial_fields_MetricsEdge(ds: DSLSchema):
    """ List all trivial fields of the MetricsEdge type """
    return (
    )
def list_trivial_fields_MetricNode(ds: DSLSchema):
    """ List all trivial fields of the MetricNode type """
    return (
        ds.MetricNode.timestamp,
        ds.MetricNode.avgValue,
        ds.MetricNode.maxValue,
        ds.MetricNode.minValue,
        ds.MetricNode.sumValue,
    )
def list_trivial_user_fields_MetricNode(ds: DSLSchema):
    """ List trivial fields of the MetricNode type accessible to USER role """
    return (
        ds.MetricNode.timestamp,
        ds.MetricNode.maxValue,
    )
def list_trivial_fields_MetricHeader(ds: DSLSchema):
    """ List all trivial fields of the MetricHeader type """
    return (
        ds.MetricHeader.metric,
        ds.MetricHeader.step,
        ds.MetricHeader.providerId,
        ds.MetricHeader.accountId,
        ds.MetricHeader.policyId,
        ds.MetricHeader.identityId,
        ds.MetricHeader.viewId,
    )
def list_trivial_user_fields_MetricHeader(ds: DSLSchema):
    """ List trivial fields of the MetricHeader type accessible to USER role """
    return (
        ds.MetricHeader.metric,
        ds.MetricHeader.providerId,
        ds.MetricHeader.accountId,
        ds.MetricHeader.identityId,
        ds.MetricHeader.viewId,
    )

# End of file: andromeda/nonpublic/graph/metrics_service.proto

# File: andromeda/nonpublic/graph/agent.proto
def list_trivial_fields_Agent(ds: DSLSchema):
    """ List all trivial fields of the Agent type """
    return (
        ds.Agent.id,
        ds.Agent.name,
        ds.Agent.description,
        ds.Agent.externalId,
        ds.Agent.type,
        ds.Agent.status,
        ds.Agent.createdAt,
        ds.Agent.numUsers,
        ds.Agent.numApplications,
        ds.Agent.numMcpServers,
        ds.Agent.numLocalMcpServers,
        ds.Agent.numNonHumanIdentities,
        ds.Agent.risk,
        ds.Agent.riskLevel,
        ds.Agent.blastRisk,
        ds.Agent.blastRiskLevel,
        ds.Agent.activityCount,
        ds.Agent.lastActivityAt,
        ds.Agent.agentActive,
        ds.Agent.usesSharedIdentity,
        ds.Agent.numAgentsSharingIdentity,
        ds.Agent.isPublishedInternal,
        ds.Agent.isPublishedExternal,
        ds.Agent.supportsAgentToAgent,
        ds.Agent.endUserAuthType,
        ds.Agent.isNotGoverned,
        ds.Agent.isGoverned,
        ds.Agent.hasUnrestrictedAccess,
        ds.Agent.outboundIdentity,
        ds.Agent.invocationType,
        ds.Agent.isRegistered,
        ds.Agent.discoverySources,
        ds.Agent.governanceState,
        ds.Agent.governedId,
        ds.Agent.scopeName,
        ds.Agent.region,
        ds.Agent.governedIdSource,
        ds.Agent.governedIdSharedCount,
        ds.Agent.onboardingState,
        ds.Agent.appsToOnboardCount,
        ds.Agent.onboardingWorkflowId,
        ds.Agent.shadowAgentType,
        ds.Agent.shadowAgentDiscoveryMechanisms,
    )
def list_trivial_user_fields_Agent(ds: DSLSchema):
    """ List trivial fields of the Agent type accessible to USER role """
    return (
        ds.Agent.id,
        ds.Agent.name,
        ds.Agent.externalId,
        ds.Agent.type,
        ds.Agent.status,
        ds.Agent.numUsers,
        ds.Agent.numApplications,
        ds.Agent.numNonHumanIdentities,
        ds.Agent.risk,
        ds.Agent.activityCount,
        ds.Agent.lastActivityAt,
        ds.Agent.agentActive,
        ds.Agent.isNotGoverned,
        ds.Agent.isGoverned,
        ds.Agent.hasUnrestrictedAccess,
        ds.Agent.outboundIdentity,
        ds.Agent.invocationType,
        ds.Agent.isRegistered,
        ds.Agent.discoverySources,
        ds.Agent.governanceState,
        ds.Agent.governedId,
        ds.Agent.scopeName,
        ds.Agent.region,
        ds.Agent.governedIdSource,
        ds.Agent.governedIdSharedCount,
        ds.Agent.onboardingState,
        ds.Agent.appsToOnboardCount,
        ds.Agent.onboardingWorkflowId,
    )
def list_trivial_fields_AgentExcessiveAgencyEvidence(ds: DSLSchema):
    """ List all trivial fields of the AgentExcessiveAgencyEvidence type """
    return (
        ds.AgentExcessiveAgencyEvidence.applicationId,
        ds.AgentExcessiveAgencyEvidence.applicationName,
        ds.AgentExcessiveAgencyEvidence.providerId,
        ds.AgentExcessiveAgencyEvidence.bound,
        ds.AgentExcessiveAgencyEvidence.highRiskAccessorCount,
    )
def list_trivial_user_fields_AgentExcessiveAgencyEvidence(ds: DSLSchema):
    """ List trivial fields of the AgentExcessiveAgencyEvidence type accessible to USER role """
    return (
        ds.AgentExcessiveAgencyEvidence.applicationId,
        ds.AgentExcessiveAgencyEvidence.applicationName,
        ds.AgentExcessiveAgencyEvidence.providerId,
        ds.AgentExcessiveAgencyEvidence.bound,
        ds.AgentExcessiveAgencyEvidence.highRiskAccessorCount,
    )
def list_trivial_fields_AgentExcessiveAgencyAccessor(ds: DSLSchema):
    """ List all trivial fields of the AgentExcessiveAgencyAccessor type """
    return (
        ds.AgentExcessiveAgencyAccessor.userId,
        ds.AgentExcessiveAgencyAccessor.name,
        ds.AgentExcessiveAgencyAccessor.email,
        ds.AgentExcessiveAgencyAccessor.reach,
        ds.AgentExcessiveAgencyAccessor.clearsBar,
    )
def list_trivial_user_fields_AgentExcessiveAgencyAccessor(ds: DSLSchema):
    """ List trivial fields of the AgentExcessiveAgencyAccessor type accessible to USER role """
    return (
        ds.AgentExcessiveAgencyAccessor.userId,
        ds.AgentExcessiveAgencyAccessor.name,
        ds.AgentExcessiveAgencyAccessor.email,
        ds.AgentExcessiveAgencyAccessor.reach,
        ds.AgentExcessiveAgencyAccessor.clearsBar,
    )
def list_trivial_fields_AgentExcessiveAgencyApplication(ds: DSLSchema):
    """ List all trivial fields of the AgentExcessiveAgencyApplication type """
    return (
        ds.AgentExcessiveAgencyApplication.applicationId,
        ds.AgentExcessiveAgencyApplication.applicationName,
        ds.AgentExcessiveAgencyApplication.providerId,
        ds.AgentExcessiveAgencyApplication.agentCapability,
        ds.AgentExcessiveAgencyApplication.capabilityMeasured,
        ds.AgentExcessiveAgencyApplication.accessorReach,
        ds.AgentExcessiveAgencyApplication.realizable,
        ds.AgentExcessiveAgencyApplication.state,
    )
def list_trivial_user_fields_AgentExcessiveAgencyApplication(ds: DSLSchema):
    """ List trivial fields of the AgentExcessiveAgencyApplication type accessible to USER role """
    return (
        ds.AgentExcessiveAgencyApplication.applicationId,
        ds.AgentExcessiveAgencyApplication.applicationName,
        ds.AgentExcessiveAgencyApplication.providerId,
        ds.AgentExcessiveAgencyApplication.agentCapability,
        ds.AgentExcessiveAgencyApplication.capabilityMeasured,
        ds.AgentExcessiveAgencyApplication.accessorReach,
        ds.AgentExcessiveAgencyApplication.realizable,
        ds.AgentExcessiveAgencyApplication.state,
    )
def list_trivial_fields_AgentExcessiveAgencyExplanation(ds: DSLSchema):
    """ List all trivial fields of the AgentExcessiveAgencyExplanation type """
    return (
        ds.AgentExcessiveAgencyExplanation.hasExcessiveAgency,
        ds.AgentExcessiveAgencyExplanation.drivingApplicationId,
        ds.AgentExcessiveAgencyExplanation.drivingApplicationName,
        ds.AgentExcessiveAgencyExplanation.bound,
    )
def list_trivial_user_fields_AgentExcessiveAgencyExplanation(ds: DSLSchema):
    """ List trivial fields of the AgentExcessiveAgencyExplanation type accessible to USER role """
    return (
        ds.AgentExcessiveAgencyExplanation.hasExcessiveAgency,
        ds.AgentExcessiveAgencyExplanation.drivingApplicationId,
        ds.AgentExcessiveAgencyExplanation.drivingApplicationName,
        ds.AgentExcessiveAgencyExplanation.bound,
    )
def list_trivial_fields_AgentDelegationConnection(ds: DSLSchema):
    """ List all trivial fields of the AgentDelegationConnection type """
    return (
    )
def list_trivial_fields_AgentDelegationEdge(ds: DSLSchema):
    """ List all trivial fields of the AgentDelegationEdge type """
    return (
    )
def list_trivial_fields_AgentDelegation(ds: DSLSchema):
    """ List all trivial fields of the AgentDelegation type """
    return (
        ds.AgentDelegation.id,
        ds.AgentDelegation.name,
        ds.AgentDelegation.childAgentId,
        ds.AgentDelegation.childAgentName,
        ds.AgentDelegation.childAgentExternalId,
        ds.AgentDelegation.childVersion,
        ds.AgentDelegation.childInstanceId,
        ds.AgentDelegation.refType,
    )
def list_trivial_fields_AgentSkillConnection(ds: DSLSchema):
    """ List all trivial fields of the AgentSkillConnection type """
    return (
    )
def list_trivial_fields_AgentSkillEdge(ds: DSLSchema):
    """ List all trivial fields of the AgentSkillEdge type """
    return (
    )
def list_trivial_fields_AgentSkill(ds: DSLSchema):
    """ List all trivial fields of the AgentSkill type """
    return (
        ds.AgentSkill.id,
        ds.AgentSkill.name,
        ds.AgentSkill.description,
        ds.AgentSkill.externalId,
        ds.AgentSkill.contentHash,
        ds.AgentSkill.content,
        ds.AgentSkill.contentTruncatedAt,
        ds.AgentSkill.source,
        ds.AgentSkill.version,
        ds.AgentSkill.providerComponentType,
        ds.AgentSkill.allowedTools,
        ds.AgentSkill.referencedTools,
        ds.AgentSkill.referencedMcpServers,
        ds.AgentSkill.referencedDomains,
        ds.AgentSkill.referencedEnvVars,
        ds.AgentSkill.referencedCommands,
        ds.AgentSkill.hasScripts,
        ds.AgentSkill.bundledFiles,
        ds.AgentSkill.hasShellInjection,
        ds.AgentSkill.modelInvocable,
        ds.AgentSkill.createdBy,
        ds.AgentSkill.modifiedBy,
        ds.AgentSkill.modifiedAt,
        ds.AgentSkill.analysisStatus,
        ds.AgentSkill.riskLevel,
        ds.AgentSkill.analysis,
        ds.AgentSkill.analyzerVersion,
        ds.AgentSkill.riskReasons,
    )
def list_trivial_fields_KnowledgeBaseConnection(ds: DSLSchema):
    """ List all trivial fields of the KnowledgeBaseConnection type """
    return (
    )
def list_trivial_fields_KnowledgeBaseEdge(ds: DSLSchema):
    """ List all trivial fields of the KnowledgeBaseEdge type """
    return (
    )
def list_trivial_fields_KnowledgeBase(ds: DSLSchema):
    """ List all trivial fields of the KnowledgeBase type """
    return (
        ds.KnowledgeBase.id,
        ds.KnowledgeBase.name,
        ds.KnowledgeBase.externalId,
        ds.KnowledgeBase.type,
        ds.KnowledgeBase.data,
    )
def list_trivial_fields_AgentModel(ds: DSLSchema):
    """ List all trivial fields of the AgentModel type """
    return (
        ds.AgentModel.name,
        ds.AgentModel.version,
        ds.AgentModel.provider,
        ds.AgentModel.kind,
        ds.AgentModel.id,
    )
def list_trivial_fields_AgentModelsConnection(ds: DSLSchema):
    """ List all trivial fields of the AgentModelsConnection type """
    return (
    )
def list_trivial_fields_AgentModelEdge(ds: DSLSchema):
    """ List all trivial fields of the AgentModelEdge type """
    return (
    )
def list_trivial_fields_AgentsConnection(ds: DSLSchema):
    """ List all trivial fields of the AgentsConnection type """
    return (
    )
def list_trivial_fields_AgentEdge(ds: DSLSchema):
    """ List all trivial fields of the AgentEdge type """
    return (
    )
def list_trivial_fields_AgentApplicationsConnection(ds: DSLSchema):
    """ List all trivial fields of the AgentApplicationsConnection type """
    return (
    )
def list_trivial_fields_AgentApplicationsEdge(ds: DSLSchema):
    """ List all trivial fields of the AgentApplicationsEdge type """
    return (
    )
def list_trivial_fields_AgentApplicationInfo(ds: DSLSchema):
    """ List all trivial fields of the AgentApplicationInfo type """
    return (
        ds.AgentApplicationInfo.connectionId,
        ds.AgentApplicationInfo.syncStatus,
        ds.AgentApplicationInfo.syncStatusUpdatedAt,
    )
def list_trivial_user_fields_AgentApplicationInfo(ds: DSLSchema):
    """ List trivial fields of the AgentApplicationInfo type accessible to USER role """
    return (
        ds.AgentApplicationInfo.connectionId,
        ds.AgentApplicationInfo.syncStatus,
        ds.AgentApplicationInfo.syncStatusUpdatedAt,
    )
def list_trivial_fields_AgentInstancesConnection(ds: DSLSchema):
    """ List all trivial fields of the AgentInstancesConnection type """
    return (
    )
def list_trivial_fields_AgentInstanceEdge(ds: DSLSchema):
    """ List all trivial fields of the AgentInstanceEdge type """
    return (
    )
def list_trivial_fields_AgentActivitiesConnection(ds: DSLSchema):
    """ List all trivial fields of the AgentActivitiesConnection type """
    return (
    )
def list_trivial_fields_AgentActivityEdge(ds: DSLSchema):
    """ List all trivial fields of the AgentActivityEdge type """
    return (
    )
def list_trivial_fields_AgentActivity(ds: DSLSchema):
    """ List all trivial fields of the AgentActivity type """
    return (
        ds.AgentActivity.id,
        ds.AgentActivity.timestamp,
        ds.AgentActivity.action,
        ds.AgentActivity.toolId,
        ds.AgentActivity.toolName,
        ds.AgentActivity.userId,
        ds.AgentActivity.userName,
        ds.AgentActivity.providerId,
        ds.AgentActivity.accountId,
        ds.AgentActivity.status,
        ds.AgentActivity.applicationId,
        ds.AgentActivity.applicationName,
        ds.AgentActivity.sessionId,
        ds.AgentActivity.sourceIp,
        ds.AgentActivity.agentExternalId,
        ds.AgentActivity.connectionId,
        ds.AgentActivity.nonHumanIdentityId,
        ds.AgentActivity.nonHumanIdentityUsername,
    )
def list_trivial_fields_AgentOpsInsightData(ds: DSLSchema):
    """ List all trivial fields of the AgentOpsInsightData type """
    return (
        ds.AgentOpsInsightData.type,
        ds.AgentOpsInsightData.category,
        ds.AgentOpsInsightData.isAccepted,
    )
def list_trivial_user_fields_AgentOpsInsightData(ds: DSLSchema):
    """ List trivial fields of the AgentOpsInsightData type accessible to USER role """
    return (
        ds.AgentOpsInsightData.type,
        ds.AgentOpsInsightData.category,
    )
def list_trivial_fields_AgentPublishingChannelsConnection(ds: DSLSchema):
    """ List all trivial fields of the AgentPublishingChannelsConnection type """
    return (
    )
def list_trivial_fields_AgentPublishingChannelEdge(ds: DSLSchema):
    """ List all trivial fields of the AgentPublishingChannelEdge type """
    return (
    )
def list_trivial_fields_AgentPublishingChannel(ds: DSLSchema):
    """ List all trivial fields of the AgentPublishingChannel type """
    return (
        ds.AgentPublishingChannel.channelType,
        ds.AgentPublishingChannel.name,
        ds.AgentPublishingChannel.externalId,
    )
def list_trivial_fields_AgentsSummary(ds: DSLSchema):
    """ List all trivial fields of the AgentsSummary type """
    return (
    )
def list_trivial_fields_DesktopAgentsSummary(ds: DSLSchema):
    """ List all trivial fields of the DesktopAgentsSummary type """
    return (
        ds.DesktopAgentsSummary.totalCount,
        ds.DesktopAgentsSummary.toolCount,
    )
def list_trivial_user_fields_DesktopAgentsSummary(ds: DSLSchema):
    """ List trivial fields of the DesktopAgentsSummary type accessible to USER role """
    return (
        ds.DesktopAgentsSummary.totalCount,
        ds.DesktopAgentsSummary.toolCount,
    )
def list_trivial_fields_AgentsGroupedByActivityBucket(ds: DSLSchema):
    """ List all trivial fields of the AgentsGroupedByActivityBucket type """
    return (
        ds.AgentsGroupedByActivityBucket.bucket,
        ds.AgentsGroupedByActivityBucket.count,
    )
def list_trivial_fields_AgentsUsersWithAccessCount(ds: DSLSchema):
    """ List all trivial fields of the AgentsUsersWithAccessCount type """
    return (
        ds.AgentsUsersWithAccessCount.total,
        ds.AgentsUsersWithAccessCount.active,
    )
def list_trivial_fields_AgentsGroupedByEndUserAuthType(ds: DSLSchema):
    """ List all trivial fields of the AgentsGroupedByEndUserAuthType type """
    return (
        ds.AgentsGroupedByEndUserAuthType.endUserAuthType,
        ds.AgentsGroupedByEndUserAuthType.count,
    )
def list_trivial_fields_AgentsGroupedByOutboundIdentity(ds: DSLSchema):
    """ List all trivial fields of the AgentsGroupedByOutboundIdentity type """
    return (
        ds.AgentsGroupedByOutboundIdentity.outboundIdentity,
        ds.AgentsGroupedByOutboundIdentity.count,
    )
def list_trivial_fields_AgentsGroupedByInvocationType(ds: DSLSchema):
    """ List all trivial fields of the AgentsGroupedByInvocationType type """
    return (
        ds.AgentsGroupedByInvocationType.invocationType,
        ds.AgentsGroupedByInvocationType.count,
    )
def list_trivial_fields_AgentsGroupedBySharedCredential(ds: DSLSchema):
    """ List all trivial fields of the AgentsGroupedBySharedCredential type """
    return (
        ds.AgentsGroupedBySharedCredential.isShared,
        ds.AgentsGroupedBySharedCredential.count,
    )
def list_trivial_fields_AgentsGroupedByType(ds: DSLSchema):
    """ List all trivial fields of the AgentsGroupedByType type """
    return (
        ds.AgentsGroupedByType.type,
        ds.AgentsGroupedByType.count,
        ds.AgentsGroupedByType.usersCount,
        ds.AgentsGroupedByType.applicationsCount,
    )
def list_trivial_fields_AgentsGroupedByClass(ds: DSLSchema):
    """ List all trivial fields of the AgentsGroupedByClass type """
    return (
        ds.AgentsGroupedByClass.agentClass,
        ds.AgentsGroupedByClass.count,
    )
def list_trivial_fields_DesktopAgentsGroupedByRegistration(ds: DSLSchema):
    """ List all trivial fields of the DesktopAgentsGroupedByRegistration type """
    return (
        ds.DesktopAgentsGroupedByRegistration.isRegistered,
        ds.DesktopAgentsGroupedByRegistration.count,
    )
def list_trivial_fields_AgentsGroupedByLicenseType(ds: DSLSchema):
    """ List all trivial fields of the AgentsGroupedByLicenseType type """
    return (
        ds.AgentsGroupedByLicenseType.licenseType,
        ds.AgentsGroupedByLicenseType.count,
    )
def list_trivial_fields_AgentApplicationsGroupedByKind(ds: DSLSchema):
    """ List all trivial fields of the AgentApplicationsGroupedByKind type """
    return (
        ds.AgentApplicationsGroupedByKind.toolType,
        ds.AgentApplicationsGroupedByKind.provenance,
        ds.AgentApplicationsGroupedByKind.count,
    )
def list_trivial_fields_AgentsGroupedByModel(ds: DSLSchema):
    """ List all trivial fields of the AgentsGroupedByModel type """
    return (
        ds.AgentsGroupedByModel.count,
        ds.AgentsGroupedByModel.usersCount,
        ds.AgentsGroupedByModel.applicationsCount,
    )
def list_trivial_fields_AgentsGroupedByModelKind(ds: DSLSchema):
    """ List all trivial fields of the AgentsGroupedByModelKind type """
    return (
        ds.AgentsGroupedByModelKind.kind,
        ds.AgentsGroupedByModelKind.count,
    )
def list_trivial_fields_AgentsGroupedByRiskLevel(ds: DSLSchema):
    """ List all trivial fields of the AgentsGroupedByRiskLevel type """
    return (
        ds.AgentsGroupedByRiskLevel.riskLevel,
        ds.AgentsGroupedByRiskLevel.count,
    )
def list_trivial_fields_AgentsGroupedByBlastRiskLevel(ds: DSLSchema):
    """ List all trivial fields of the AgentsGroupedByBlastRiskLevel type """
    return (
        ds.AgentsGroupedByBlastRiskLevel.blastRiskLevel,
        ds.AgentsGroupedByBlastRiskLevel.count,
    )
def list_trivial_fields_AgentsGroupedByActivityStatus(ds: DSLSchema):
    """ List all trivial fields of the AgentsGroupedByActivityStatus type """
    return (
        ds.AgentsGroupedByActivityStatus.status,
        ds.AgentsGroupedByActivityStatus.count,
    )
def list_trivial_fields_AgentsGroupedByOnboardingState(ds: DSLSchema):
    """ List all trivial fields of the AgentsGroupedByOnboardingState type """
    return (
        ds.AgentsGroupedByOnboardingState.onboardingState,
        ds.AgentsGroupedByOnboardingState.count,
    )
def list_trivial_fields_AgentsGroupedByOwnerSignificance(ds: DSLSchema):
    """ List all trivial fields of the AgentsGroupedByOwnerSignificance type """
    return (
        ds.AgentsGroupedByOwnerSignificance.ownerSignificance,
        ds.AgentsGroupedByOwnerSignificance.count,
    )
def list_trivial_fields_AgentGroupedByOpsInsight(ds: DSLSchema):
    """ List all trivial fields of the AgentGroupedByOpsInsight type """
    return (
        ds.AgentGroupedByOpsInsight.opsInsight,
        ds.AgentGroupedByOpsInsight.count,
        ds.AgentGroupedByOpsInsight.level,
    )
def list_trivial_fields_AgentsGroupedByStatus(ds: DSLSchema):
    """ List all trivial fields of the AgentsGroupedByStatus type """
    return (
        ds.AgentsGroupedByStatus.status,
        ds.AgentsGroupedByStatus.count,
    )

# End of file: andromeda/nonpublic/graph/agent.proto

# File: andromeda/nonpublic/graph/notification_history_service.proto
def list_trivial_fields_NotificationHistoryConnection(ds: DSLSchema):
    """ List all trivial fields of the NotificationHistoryConnection type """
    return (
    )
def list_trivial_fields_NotificationHistoryEdge(ds: DSLSchema):
    """ List all trivial fields of the NotificationHistoryEdge type """
    return (
    )
def list_trivial_fields_NotificationHistoryIdentityConnection(ds: DSLSchema):
    """ List all trivial fields of the NotificationHistoryIdentityConnection type """
    return (
    )
def list_trivial_fields_NotificationHistoryIdentityEdge(ds: DSLSchema):
    """ List all trivial fields of the NotificationHistoryIdentityEdge type """
    return (
    )
def list_trivial_fields_NotificationHistoryNode(ds: DSLSchema):
    """ List all trivial fields of the NotificationHistoryNode type """
    return (
        ds.NotificationHistoryNode.id,
        ds.NotificationHistoryNode.eventTime,
        ds.NotificationHistoryNode.fromAddress,
        ds.NotificationHistoryNode.moduleType,
        ds.NotificationHistoryNode.templateType,
        ds.NotificationHistoryNode.modes,
        ds.NotificationHistoryNode.eventLevel,
        ds.NotificationHistoryNode.error,
    )
def list_trivial_user_fields_NotificationHistoryNode(ds: DSLSchema):
    """ List trivial fields of the NotificationHistoryNode type accessible to USER role """
    return (
        ds.NotificationHistoryNode.id,
        ds.NotificationHistoryNode.eventTime,
        ds.NotificationHistoryNode.fromAddress,
        ds.NotificationHistoryNode.moduleType,
        ds.NotificationHistoryNode.templateType,
        ds.NotificationHistoryNode.modes,
        ds.NotificationHistoryNode.eventLevel,
        ds.NotificationHistoryNode.error,
    )
def list_trivial_fields_NotificationHistorySenderData(ds: DSLSchema):
    """ List all trivial fields of the NotificationHistorySenderData type """
    return (
        ds.NotificationHistorySenderData.type,
        ds.NotificationHistorySenderData.identityId,
        ds.NotificationHistorySenderData.name,
    )
def list_trivial_user_fields_NotificationHistorySenderData(ds: DSLSchema):
    """ List trivial fields of the NotificationHistorySenderData type accessible to USER role """
    return (
        ds.NotificationHistorySenderData.type,
        ds.NotificationHistorySenderData.identityId,
        ds.NotificationHistorySenderData.name,
    )
def list_trivial_fields_NotificationHistoryIdentityData(ds: DSLSchema):
    """ List all trivial fields of the NotificationHistoryIdentityData type """
    return (
        ds.NotificationHistoryIdentityData.identityId,
        ds.NotificationHistoryIdentityData.name,
    )
def list_trivial_user_fields_NotificationHistoryIdentityData(ds: DSLSchema):
    """ List trivial fields of the NotificationHistoryIdentityData type accessible to USER role """
    return (
        ds.NotificationHistoryIdentityData.identityId,
        ds.NotificationHistoryIdentityData.name,
    )
def list_trivial_fields_NotificationHistoryMailData(ds: DSLSchema):
    """ List all trivial fields of the NotificationHistoryMailData type """
    return (
        ds.NotificationHistoryMailData.to,
        ds.NotificationHistoryMailData.cc,
        ds.NotificationHistoryMailData.bcc,
        ds.NotificationHistoryMailData.subject,
        ds.NotificationHistoryMailData.content,
    )
def list_trivial_user_fields_NotificationHistoryMailData(ds: DSLSchema):
    """ List trivial fields of the NotificationHistoryMailData type accessible to USER role """
    return (
        ds.NotificationHistoryMailData.to,
        ds.NotificationHistoryMailData.cc,
        ds.NotificationHistoryMailData.bcc,
        ds.NotificationHistoryMailData.subject,
        ds.NotificationHistoryMailData.content,
    )

# End of file: andromeda/nonpublic/graph/notification_history_service.proto

# File: andromeda/nonpublic/graph/automation_workflow_service.proto
def list_trivial_fields_AutomationWorkflowConnection(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowConnection type """
    return (
    )
def list_trivial_fields_AutomationWorkflowEdge(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowEdge type """
    return (
    )
def list_trivial_fields_AutomationWorkflowNode(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowNode type """
    return (
        ds.AutomationWorkflowNode.id,
        ds.AutomationWorkflowNode.name,
        ds.AutomationWorkflowNode.description,
        ds.AutomationWorkflowNode.enabled,
        ds.AutomationWorkflowNode.ownerIdentityId,
        ds.AutomationWorkflowNode.triggerType,
        ds.AutomationWorkflowNode.triggerDescription,
        ds.AutomationWorkflowNode.stepCount,
        ds.AutomationWorkflowNode.createdAt,
        ds.AutomationWorkflowNode.updatedAt,
        ds.AutomationWorkflowNode.createdBy,
        ds.AutomationWorkflowNode.updatedBy,
        ds.AutomationWorkflowNode.publishedVersion,
        ds.AutomationWorkflowNode.hasUnpublishedChanges,
        ds.AutomationWorkflowNode.callableAs,
    )
def list_trivial_user_fields_AutomationWorkflowNode(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowNode type accessible to USER role """
    return (
        ds.AutomationWorkflowNode.id,
        ds.AutomationWorkflowNode.name,
        ds.AutomationWorkflowNode.description,
        ds.AutomationWorkflowNode.enabled,
        ds.AutomationWorkflowNode.ownerIdentityId,
        ds.AutomationWorkflowNode.triggerType,
        ds.AutomationWorkflowNode.triggerDescription,
        ds.AutomationWorkflowNode.stepCount,
        ds.AutomationWorkflowNode.createdAt,
        ds.AutomationWorkflowNode.updatedAt,
        ds.AutomationWorkflowNode.createdBy,
        ds.AutomationWorkflowNode.updatedBy,
        ds.AutomationWorkflowNode.publishedVersion,
        ds.AutomationWorkflowNode.hasUnpublishedChanges,
        ds.AutomationWorkflowNode.callableAs,
    )
def list_trivial_fields_AutomationWorkflowStepView(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowStepView type """
    return (
        ds.AutomationWorkflowStepView.id,
        ds.AutomationWorkflowStepView.parentScopeStepId,
        ds.AutomationWorkflowStepView.branch,
        ds.AutomationWorkflowStepView.index,
        ds.AutomationWorkflowStepView.stepType,
        ds.AutomationWorkflowStepView.flowControlType,
        ds.AutomationWorkflowStepView.label,
    )
def list_trivial_user_fields_AutomationWorkflowStepView(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowStepView type accessible to USER role """
    return (
        ds.AutomationWorkflowStepView.id,
        ds.AutomationWorkflowStepView.parentScopeStepId,
        ds.AutomationWorkflowStepView.branch,
        ds.AutomationWorkflowStepView.index,
        ds.AutomationWorkflowStepView.stepType,
        ds.AutomationWorkflowStepView.flowControlType,
        ds.AutomationWorkflowStepView.label,
    )
def list_trivial_fields_AutomationWorkflowIfView(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowIfView type """
    return (
        ds.AutomationWorkflowIfView.elseRemoved,
    )
def list_trivial_user_fields_AutomationWorkflowIfView(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowIfView type accessible to USER role """
    return (
        ds.AutomationWorkflowIfView.elseRemoved,
    )
def list_trivial_fields_AutomationWorkflowForEachView(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowForEachView type """
    return (
        ds.AutomationWorkflowForEachView.itemName,
        ds.AutomationWorkflowForEachView.maxItems,
    )
def list_trivial_user_fields_AutomationWorkflowForEachView(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowForEachView type accessible to USER role """
    return (
        ds.AutomationWorkflowForEachView.itemName,
        ds.AutomationWorkflowForEachView.maxItems,
    )
def list_trivial_fields_AutomationWorkflowsSummary(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowsSummary type """
    return (
        ds.AutomationWorkflowsSummary.totalCount,
        ds.AutomationWorkflowsSummary.createdThisMonth,
    )
def list_trivial_user_fields_AutomationWorkflowsSummary(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowsSummary type accessible to USER role """
    return (
        ds.AutomationWorkflowsSummary.totalCount,
        ds.AutomationWorkflowsSummary.createdThisMonth,
    )
def list_trivial_fields_AutomationWorkflowsGroupedByEnabled(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowsGroupedByEnabled type """
    return (
        ds.AutomationWorkflowsGroupedByEnabled.enabled,
        ds.AutomationWorkflowsGroupedByEnabled.count,
    )
def list_trivial_user_fields_AutomationWorkflowsGroupedByEnabled(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowsGroupedByEnabled type accessible to USER role """
    return (
        ds.AutomationWorkflowsGroupedByEnabled.enabled,
        ds.AutomationWorkflowsGroupedByEnabled.count,
    )
def list_trivial_fields_AutomationWorkflowsGroupedByTriggerType(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowsGroupedByTriggerType type """
    return (
        ds.AutomationWorkflowsGroupedByTriggerType.triggerType,
        ds.AutomationWorkflowsGroupedByTriggerType.count,
    )
def list_trivial_user_fields_AutomationWorkflowsGroupedByTriggerType(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowsGroupedByTriggerType type accessible to USER role """
    return (
        ds.AutomationWorkflowsGroupedByTriggerType.triggerType,
        ds.AutomationWorkflowsGroupedByTriggerType.count,
    )
def list_trivial_fields_AutomationWorkflowStepCatalog(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowStepCatalog type """
    return (
    )
def list_trivial_fields_AutomationWorkflowCatalogEntry(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowCatalogEntry type """
    return (
        ds.AutomationWorkflowCatalogEntry.stepType,
        ds.AutomationWorkflowCatalogEntry.flowControlType,
        ds.AutomationWorkflowCatalogEntry.category,
        ds.AutomationWorkflowCatalogEntry.displayName,
        ds.AutomationWorkflowCatalogEntry.description,
        ds.AutomationWorkflowCatalogEntry.available,
        ds.AutomationWorkflowCatalogEntry.unavailableReason,
    )
def list_trivial_fields_AutomationWorkflowContextVariable(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowContextVariable type """
    return (
        ds.AutomationWorkflowContextVariable.path,
        ds.AutomationWorkflowContextVariable.valueType,
        ds.AutomationWorkflowContextVariable.sourceStepId,
        ds.AutomationWorkflowContextVariable.description,
        ds.AutomationWorkflowContextVariable.sensitive,
    )
def list_trivial_user_fields_AutomationWorkflowContextVariable(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowContextVariable type accessible to USER role """
    return (
        ds.AutomationWorkflowContextVariable.path,
        ds.AutomationWorkflowContextVariable.valueType,
        ds.AutomationWorkflowContextVariable.sourceStepId,
        ds.AutomationWorkflowContextVariable.description,
        ds.AutomationWorkflowContextVariable.sensitive,
    )
def list_trivial_fields_AutomationWorkflowActionCatalog(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowActionCatalog type """
    return (
        ds.AutomationWorkflowActionCatalog.totalCount,
    )
def list_trivial_user_fields_AutomationWorkflowActionCatalog(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowActionCatalog type accessible to USER role """
    return (
        ds.AutomationWorkflowActionCatalog.totalCount,
    )
def list_trivial_fields_AutomationWorkflowActionDetail(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowActionDetail type """
    return (
        ds.AutomationWorkflowActionDetail.action,
        ds.AutomationWorkflowActionDetail.version,
        ds.AutomationWorkflowActionDetail.latestVersion,
        ds.AutomationWorkflowActionDetail.workflowId,
        ds.AutomationWorkflowActionDetail.createdAt,
        ds.AutomationWorkflowActionDetail.createdBy,
    )
def list_trivial_user_fields_AutomationWorkflowActionDetail(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowActionDetail type accessible to USER role """
    return (
        ds.AutomationWorkflowActionDetail.action,
        ds.AutomationWorkflowActionDetail.version,
        ds.AutomationWorkflowActionDetail.latestVersion,
        ds.AutomationWorkflowActionDetail.workflowId,
        ds.AutomationWorkflowActionDetail.createdAt,
        ds.AutomationWorkflowActionDetail.createdBy,
    )
def list_trivial_fields_AutomationWorkflowCustomActionDefinition(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowCustomActionDefinition type """
    return (
        ds.AutomationWorkflowCustomActionDefinition.id,
    )
def list_trivial_fields_AutomationWorkflowWebhookView(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowWebhookView type """
    return (
        ds.AutomationWorkflowWebhookView.url,
        ds.AutomationWorkflowWebhookView.method,
        ds.AutomationWorkflowWebhookView.hasBearerToken,
        ds.AutomationWorkflowWebhookView.hasSigningSecret,
    )
def list_trivial_fields_AutomationWorkflowFunctionView(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowFunctionView type """
    return (
        ds.AutomationWorkflowFunctionView.runtime,
        ds.AutomationWorkflowFunctionView.source,
    )
def list_trivial_fields_AutomationWorkflowActionVersionSummary(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowActionVersionSummary type """
    return (
        ds.AutomationWorkflowActionVersionSummary.version,
        ds.AutomationWorkflowActionVersionSummary.createdAt,
        ds.AutomationWorkflowActionVersionSummary.createdBy,
        ds.AutomationWorkflowActionVersionSummary.note,
        ds.AutomationWorkflowActionVersionSummary.pinnedByCount,
    )
def list_trivial_user_fields_AutomationWorkflowActionVersionSummary(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowActionVersionSummary type accessible to USER role """
    return (
        ds.AutomationWorkflowActionVersionSummary.version,
        ds.AutomationWorkflowActionVersionSummary.createdAt,
        ds.AutomationWorkflowActionVersionSummary.createdBy,
        ds.AutomationWorkflowActionVersionSummary.note,
        ds.AutomationWorkflowActionVersionSummary.pinnedByCount,
    )
def list_trivial_fields_AutomationWorkflowActionUsage(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowActionUsage type """
    return (
        ds.AutomationWorkflowActionUsage.workflowId,
        ds.AutomationWorkflowActionUsage.workflowName,
        ds.AutomationWorkflowActionUsage.workflowVersion,
        ds.AutomationWorkflowActionUsage.actionVersion,
        ds.AutomationWorkflowActionUsage.enabled,
        ds.AutomationWorkflowActionUsage.stepIds,
    )
def list_trivial_user_fields_AutomationWorkflowActionUsage(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowActionUsage type accessible to USER role """
    return (
        ds.AutomationWorkflowActionUsage.workflowId,
        ds.AutomationWorkflowActionUsage.workflowName,
        ds.AutomationWorkflowActionUsage.workflowVersion,
        ds.AutomationWorkflowActionUsage.actionVersion,
        ds.AutomationWorkflowActionUsage.enabled,
        ds.AutomationWorkflowActionUsage.stepIds,
    )
def list_trivial_fields_AutomationWorkflowExecutionConnection(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowExecutionConnection type """
    return (
    )
def list_trivial_fields_AutomationWorkflowExecutionEdge(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowExecutionEdge type """
    return (
    )
def list_trivial_fields_AutomationWorkflowExecutionNode(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowExecutionNode type """
    return (
        ds.AutomationWorkflowExecutionNode.id,
        ds.AutomationWorkflowExecutionNode.displayId,
        ds.AutomationWorkflowExecutionNode.workflowId,
        ds.AutomationWorkflowExecutionNode.workflowName,
        ds.AutomationWorkflowExecutionNode.version,
        ds.AutomationWorkflowExecutionNode.status,
        ds.AutomationWorkflowExecutionNode.dryRun,
        ds.AutomationWorkflowExecutionNode.triggerType,
        ds.AutomationWorkflowExecutionNode.startedBy,
        ds.AutomationWorkflowExecutionNode.argsJson,
        ds.AutomationWorkflowExecutionNode.outputsJson,
        ds.AutomationWorkflowExecutionNode.createdAt,
        ds.AutomationWorkflowExecutionNode.startedAt,
        ds.AutomationWorkflowExecutionNode.endedAt,
        ds.AutomationWorkflowExecutionNode.retryOfExecutionId,
        ds.AutomationWorkflowExecutionNode.blockedByExecutionId,
        ds.AutomationWorkflowExecutionNode.parentExecutionId,
        ds.AutomationWorkflowExecutionNode.currentStepExecutionId,
    )
def list_trivial_user_fields_AutomationWorkflowExecutionNode(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowExecutionNode type accessible to USER role """
    return (
        ds.AutomationWorkflowExecutionNode.id,
        ds.AutomationWorkflowExecutionNode.displayId,
        ds.AutomationWorkflowExecutionNode.workflowId,
        ds.AutomationWorkflowExecutionNode.workflowName,
        ds.AutomationWorkflowExecutionNode.version,
        ds.AutomationWorkflowExecutionNode.status,
        ds.AutomationWorkflowExecutionNode.dryRun,
        ds.AutomationWorkflowExecutionNode.triggerType,
        ds.AutomationWorkflowExecutionNode.startedBy,
        ds.AutomationWorkflowExecutionNode.argsJson,
        ds.AutomationWorkflowExecutionNode.outputsJson,
        ds.AutomationWorkflowExecutionNode.createdAt,
        ds.AutomationWorkflowExecutionNode.startedAt,
        ds.AutomationWorkflowExecutionNode.endedAt,
        ds.AutomationWorkflowExecutionNode.retryOfExecutionId,
        ds.AutomationWorkflowExecutionNode.blockedByExecutionId,
        ds.AutomationWorkflowExecutionNode.parentExecutionId,
        ds.AutomationWorkflowExecutionNode.currentStepExecutionId,
    )
def list_trivial_fields_AutomationWorkflowStepExecutionView(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowStepExecutionView type """
    return (
        ds.AutomationWorkflowStepExecutionView.id,
        ds.AutomationWorkflowStepExecutionView.stepId,
        ds.AutomationWorkflowStepExecutionView.path,
        ds.AutomationWorkflowStepExecutionView.parentStepExecutionId,
        ds.AutomationWorkflowStepExecutionView.branch,
        ds.AutomationWorkflowStepExecutionView.iteration,
        ds.AutomationWorkflowStepExecutionView.index,
        ds.AutomationWorkflowStepExecutionView.depth,
        ds.AutomationWorkflowStepExecutionView.label,
        ds.AutomationWorkflowStepExecutionView.stepType,
        ds.AutomationWorkflowStepExecutionView.flowControlType,
        ds.AutomationWorkflowStepExecutionView.action,
        ds.AutomationWorkflowStepExecutionView.status,
        ds.AutomationWorkflowStepExecutionView.note,
        ds.AutomationWorkflowStepExecutionView.condition,
        ds.AutomationWorkflowStepExecutionView.conditionValueJson,
        ds.AutomationWorkflowStepExecutionView.itemsCount,
        ds.AutomationWorkflowStepExecutionView.inputsJson,
        ds.AutomationWorkflowStepExecutionView.outputsJson,
        ds.AutomationWorkflowStepExecutionView.startedAt,
        ds.AutomationWorkflowStepExecutionView.endedAt,
    )
def list_trivial_user_fields_AutomationWorkflowStepExecutionView(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowStepExecutionView type accessible to USER role """
    return (
        ds.AutomationWorkflowStepExecutionView.id,
        ds.AutomationWorkflowStepExecutionView.stepId,
        ds.AutomationWorkflowStepExecutionView.path,
        ds.AutomationWorkflowStepExecutionView.parentStepExecutionId,
        ds.AutomationWorkflowStepExecutionView.branch,
        ds.AutomationWorkflowStepExecutionView.iteration,
        ds.AutomationWorkflowStepExecutionView.index,
        ds.AutomationWorkflowStepExecutionView.depth,
        ds.AutomationWorkflowStepExecutionView.label,
        ds.AutomationWorkflowStepExecutionView.stepType,
        ds.AutomationWorkflowStepExecutionView.flowControlType,
        ds.AutomationWorkflowStepExecutionView.action,
        ds.AutomationWorkflowStepExecutionView.status,
        ds.AutomationWorkflowStepExecutionView.note,
        ds.AutomationWorkflowStepExecutionView.condition,
        ds.AutomationWorkflowStepExecutionView.conditionValueJson,
        ds.AutomationWorkflowStepExecutionView.itemsCount,
        ds.AutomationWorkflowStepExecutionView.inputsJson,
        ds.AutomationWorkflowStepExecutionView.outputsJson,
        ds.AutomationWorkflowStepExecutionView.startedAt,
        ds.AutomationWorkflowStepExecutionView.endedAt,
    )
def list_trivial_fields_AutomationWorkflowActionExecutionConnection(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowActionExecutionConnection type """
    return (
    )
def list_trivial_fields_AutomationWorkflowActionExecutionEdge(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowActionExecutionEdge type """
    return (
    )
def list_trivial_fields_AutomationWorkflowActionExecutionNode(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowActionExecutionNode type """
    return (
        ds.AutomationWorkflowActionExecutionNode.id,
        ds.AutomationWorkflowActionExecutionNode.action,
        ds.AutomationWorkflowActionExecutionNode.actionVersion,
        ds.AutomationWorkflowActionExecutionNode.kind,
        ds.AutomationWorkflowActionExecutionNode.status,
        ds.AutomationWorkflowActionExecutionNode.dryRun,
        ds.AutomationWorkflowActionExecutionNode.workflowExecutionId,
        ds.AutomationWorkflowActionExecutionNode.workflowExecutionDisplayId,
        ds.AutomationWorkflowActionExecutionNode.stepExecutionId,
        ds.AutomationWorkflowActionExecutionNode.stepPath,
        ds.AutomationWorkflowActionExecutionNode.inputsJson,
        ds.AutomationWorkflowActionExecutionNode.outputsJson,
        ds.AutomationWorkflowActionExecutionNode.createdAt,
        ds.AutomationWorkflowActionExecutionNode.startedAt,
        ds.AutomationWorkflowActionExecutionNode.endedAt,
    )
def list_trivial_user_fields_AutomationWorkflowActionExecutionNode(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowActionExecutionNode type accessible to USER role """
    return (
        ds.AutomationWorkflowActionExecutionNode.id,
        ds.AutomationWorkflowActionExecutionNode.action,
        ds.AutomationWorkflowActionExecutionNode.actionVersion,
        ds.AutomationWorkflowActionExecutionNode.kind,
        ds.AutomationWorkflowActionExecutionNode.status,
        ds.AutomationWorkflowActionExecutionNode.dryRun,
        ds.AutomationWorkflowActionExecutionNode.workflowExecutionId,
        ds.AutomationWorkflowActionExecutionNode.workflowExecutionDisplayId,
        ds.AutomationWorkflowActionExecutionNode.stepExecutionId,
        ds.AutomationWorkflowActionExecutionNode.stepPath,
        ds.AutomationWorkflowActionExecutionNode.inputsJson,
        ds.AutomationWorkflowActionExecutionNode.outputsJson,
        ds.AutomationWorkflowActionExecutionNode.createdAt,
        ds.AutomationWorkflowActionExecutionNode.startedAt,
        ds.AutomationWorkflowActionExecutionNode.endedAt,
    )
def list_trivial_fields_AutomationWorkflowAttemptView(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowAttemptView type """
    return (
        ds.AutomationWorkflowAttemptView.id,
        ds.AutomationWorkflowAttemptView.number,
        ds.AutomationWorkflowAttemptView.startedAt,
        ds.AutomationWorkflowAttemptView.endedAt,
        ds.AutomationWorkflowAttemptView.succeeded,
        ds.AutomationWorkflowAttemptView.console,
        ds.AutomationWorkflowAttemptView.consoleTruncated,
    )
def list_trivial_user_fields_AutomationWorkflowAttemptView(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowAttemptView type accessible to USER role """
    return (
        ds.AutomationWorkflowAttemptView.id,
        ds.AutomationWorkflowAttemptView.number,
        ds.AutomationWorkflowAttemptView.startedAt,
        ds.AutomationWorkflowAttemptView.endedAt,
        ds.AutomationWorkflowAttemptView.succeeded,
    )
def list_trivial_fields_AutomationWorkflowHttpExchangeView(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowHttpExchangeView type """
    return (
        ds.AutomationWorkflowHttpExchangeView.method,
        ds.AutomationWorkflowHttpExchangeView.url,
        ds.AutomationWorkflowHttpExchangeView.requestBody,
        ds.AutomationWorkflowHttpExchangeView.requestTruncated,
        ds.AutomationWorkflowHttpExchangeView.sent,
        ds.AutomationWorkflowHttpExchangeView.status,
        ds.AutomationWorkflowHttpExchangeView.responseBody,
        ds.AutomationWorkflowHttpExchangeView.responseTruncated,
        ds.AutomationWorkflowHttpExchangeView.durationMs,
    )
def list_trivial_fields_AutomationWorkflowTrailEvent(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowTrailEvent type """
    return (
        ds.AutomationWorkflowTrailEvent.id,
        ds.AutomationWorkflowTrailEvent.occurredAt,
        ds.AutomationWorkflowTrailEvent.stepExecutionId,
        ds.AutomationWorkflowTrailEvent.actionExecutionId,
    )
def list_trivial_user_fields_AutomationWorkflowTrailEvent(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowTrailEvent type accessible to USER role """
    return (
        ds.AutomationWorkflowTrailEvent.id,
        ds.AutomationWorkflowTrailEvent.occurredAt,
        ds.AutomationWorkflowTrailEvent.stepExecutionId,
        ds.AutomationWorkflowTrailEvent.actionExecutionId,
    )
def list_trivial_fields_AutomationWorkflowRunStartedEvent(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowRunStartedEvent type """
    return (
        ds.AutomationWorkflowRunStartedEvent.version,
        ds.AutomationWorkflowRunStartedEvent.dryRun,
    )
def list_trivial_user_fields_AutomationWorkflowRunStartedEvent(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowRunStartedEvent type accessible to USER role """
    return (
        ds.AutomationWorkflowRunStartedEvent.version,
        ds.AutomationWorkflowRunStartedEvent.dryRun,
    )
def list_trivial_fields_AutomationWorkflowRunEndedEvent(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowRunEndedEvent type """
    return (
        ds.AutomationWorkflowRunEndedEvent.status,
    )
def list_trivial_user_fields_AutomationWorkflowRunEndedEvent(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowRunEndedEvent type accessible to USER role """
    return (
        ds.AutomationWorkflowRunEndedEvent.status,
    )
def list_trivial_fields_AutomationWorkflowRunCancelledEvent(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowRunCancelledEvent type """
    return (
        ds.AutomationWorkflowRunCancelledEvent.cancelledById,
        ds.AutomationWorkflowRunCancelledEvent.cancelledByEmail,
    )
def list_trivial_user_fields_AutomationWorkflowRunCancelledEvent(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowRunCancelledEvent type accessible to USER role """
    return (
        ds.AutomationWorkflowRunCancelledEvent.cancelledById,
        ds.AutomationWorkflowRunCancelledEvent.cancelledByEmail,
    )
def list_trivial_fields_AutomationWorkflowStepStartedEvent(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowStepStartedEvent type """
    return (
        ds.AutomationWorkflowStepStartedEvent.stepId,
        ds.AutomationWorkflowStepStartedEvent.path,
    )
def list_trivial_user_fields_AutomationWorkflowStepStartedEvent(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowStepStartedEvent type accessible to USER role """
    return (
        ds.AutomationWorkflowStepStartedEvent.stepId,
        ds.AutomationWorkflowStepStartedEvent.path,
    )
def list_trivial_fields_AutomationWorkflowStepSucceededEvent(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowStepSucceededEvent type """
    return (
        ds.AutomationWorkflowStepSucceededEvent.stepId,
        ds.AutomationWorkflowStepSucceededEvent.path,
    )
def list_trivial_user_fields_AutomationWorkflowStepSucceededEvent(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowStepSucceededEvent type accessible to USER role """
    return (
        ds.AutomationWorkflowStepSucceededEvent.stepId,
        ds.AutomationWorkflowStepSucceededEvent.path,
    )
def list_trivial_fields_AutomationWorkflowStepFailedEvent(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowStepFailedEvent type """
    return (
        ds.AutomationWorkflowStepFailedEvent.stepId,
        ds.AutomationWorkflowStepFailedEvent.path,
        ds.AutomationWorkflowStepFailedEvent.runContinued,
    )
def list_trivial_user_fields_AutomationWorkflowStepFailedEvent(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowStepFailedEvent type accessible to USER role """
    return (
        ds.AutomationWorkflowStepFailedEvent.stepId,
        ds.AutomationWorkflowStepFailedEvent.path,
        ds.AutomationWorkflowStepFailedEvent.runContinued,
    )
def list_trivial_fields_AutomationWorkflowStepSkippedEvent(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowStepSkippedEvent type """
    return (
        ds.AutomationWorkflowStepSkippedEvent.stepId,
        ds.AutomationWorkflowStepSkippedEvent.path,
        ds.AutomationWorkflowStepSkippedEvent.reason,
    )
def list_trivial_user_fields_AutomationWorkflowStepSkippedEvent(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowStepSkippedEvent type accessible to USER role """
    return (
        ds.AutomationWorkflowStepSkippedEvent.stepId,
        ds.AutomationWorkflowStepSkippedEvent.path,
        ds.AutomationWorkflowStepSkippedEvent.reason,
    )
def list_trivial_fields_AutomationWorkflowBranchTakenEvent(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowBranchTakenEvent type """
    return (
        ds.AutomationWorkflowBranchTakenEvent.stepId,
        ds.AutomationWorkflowBranchTakenEvent.branch,
        ds.AutomationWorkflowBranchTakenEvent.condition,
        ds.AutomationWorkflowBranchTakenEvent.conditionValueJson,
    )
def list_trivial_user_fields_AutomationWorkflowBranchTakenEvent(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowBranchTakenEvent type accessible to USER role """
    return (
        ds.AutomationWorkflowBranchTakenEvent.stepId,
        ds.AutomationWorkflowBranchTakenEvent.branch,
        ds.AutomationWorkflowBranchTakenEvent.condition,
        ds.AutomationWorkflowBranchTakenEvent.conditionValueJson,
    )
def list_trivial_fields_AutomationWorkflowWaitStartedEvent(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowWaitStartedEvent type """
    return (
        ds.AutomationWorkflowWaitStartedEvent.stepId,
        ds.AutomationWorkflowWaitStartedEvent.condition,
        ds.AutomationWorkflowWaitStartedEvent.until,
        ds.AutomationWorkflowWaitStartedEvent.timeoutAt,
        ds.AutomationWorkflowWaitStartedEvent.everySeconds,
    )
def list_trivial_user_fields_AutomationWorkflowWaitStartedEvent(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowWaitStartedEvent type accessible to USER role """
    return (
        ds.AutomationWorkflowWaitStartedEvent.stepId,
        ds.AutomationWorkflowWaitStartedEvent.condition,
        ds.AutomationWorkflowWaitStartedEvent.until,
        ds.AutomationWorkflowWaitStartedEvent.timeoutAt,
        ds.AutomationWorkflowWaitStartedEvent.everySeconds,
    )
def list_trivial_fields_AutomationWorkflowWaitCheckedEvent(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowWaitCheckedEvent type """
    return (
        ds.AutomationWorkflowWaitCheckedEvent.stepId,
        ds.AutomationWorkflowWaitCheckedEvent.checkAction,
        ds.AutomationWorkflowWaitCheckedEvent.checkOutputsJson,
        ds.AutomationWorkflowWaitCheckedEvent.conditionValueJson,
    )
def list_trivial_user_fields_AutomationWorkflowWaitCheckedEvent(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowWaitCheckedEvent type accessible to USER role """
    return (
        ds.AutomationWorkflowWaitCheckedEvent.stepId,
        ds.AutomationWorkflowWaitCheckedEvent.checkAction,
        ds.AutomationWorkflowWaitCheckedEvent.checkOutputsJson,
        ds.AutomationWorkflowWaitCheckedEvent.conditionValueJson,
    )
def list_trivial_fields_AutomationWorkflowWaitEndedEvent(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowWaitEndedEvent type """
    return (
        ds.AutomationWorkflowWaitEndedEvent.stepId,
        ds.AutomationWorkflowWaitEndedEvent.satisfied,
        ds.AutomationWorkflowWaitEndedEvent.timedOut,
    )
def list_trivial_user_fields_AutomationWorkflowWaitEndedEvent(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowWaitEndedEvent type accessible to USER role """
    return (
        ds.AutomationWorkflowWaitEndedEvent.stepId,
        ds.AutomationWorkflowWaitEndedEvent.satisfied,
        ds.AutomationWorkflowWaitEndedEvent.timedOut,
    )
def list_trivial_fields_AutomationWorkflowActionAttemptStartedEvent(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowActionAttemptStartedEvent type """
    return (
        ds.AutomationWorkflowActionAttemptStartedEvent.action,
        ds.AutomationWorkflowActionAttemptStartedEvent.actionVersion,
        ds.AutomationWorkflowActionAttemptStartedEvent.attempt,
    )
def list_trivial_user_fields_AutomationWorkflowActionAttemptStartedEvent(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowActionAttemptStartedEvent type accessible to USER role """
    return (
        ds.AutomationWorkflowActionAttemptStartedEvent.action,
        ds.AutomationWorkflowActionAttemptStartedEvent.actionVersion,
        ds.AutomationWorkflowActionAttemptStartedEvent.attempt,
    )
def list_trivial_fields_AutomationWorkflowActionAttemptFailedEvent(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowActionAttemptFailedEvent type """
    return (
        ds.AutomationWorkflowActionAttemptFailedEvent.action,
        ds.AutomationWorkflowActionAttemptFailedEvent.attempt,
        ds.AutomationWorkflowActionAttemptFailedEvent.willRetry,
    )
def list_trivial_user_fields_AutomationWorkflowActionAttemptFailedEvent(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowActionAttemptFailedEvent type accessible to USER role """
    return (
        ds.AutomationWorkflowActionAttemptFailedEvent.action,
        ds.AutomationWorkflowActionAttemptFailedEvent.attempt,
        ds.AutomationWorkflowActionAttemptFailedEvent.willRetry,
    )
def list_trivial_fields_AutomationWorkflowActionSucceededEvent(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowActionSucceededEvent type """
    return (
        ds.AutomationWorkflowActionSucceededEvent.action,
        ds.AutomationWorkflowActionSucceededEvent.actionVersion,
        ds.AutomationWorkflowActionSucceededEvent.attempts,
        ds.AutomationWorkflowActionSucceededEvent.outputsJson,
    )
def list_trivial_user_fields_AutomationWorkflowActionSucceededEvent(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowActionSucceededEvent type accessible to USER role """
    return (
        ds.AutomationWorkflowActionSucceededEvent.action,
        ds.AutomationWorkflowActionSucceededEvent.actionVersion,
        ds.AutomationWorkflowActionSucceededEvent.attempts,
        ds.AutomationWorkflowActionSucceededEvent.outputsJson,
    )
def list_trivial_fields_AutomationWorkflowActionFailedEvent(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowActionFailedEvent type """
    return (
        ds.AutomationWorkflowActionFailedEvent.action,
        ds.AutomationWorkflowActionFailedEvent.actionVersion,
        ds.AutomationWorkflowActionFailedEvent.attempts,
    )
def list_trivial_user_fields_AutomationWorkflowActionFailedEvent(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowActionFailedEvent type accessible to USER role """
    return (
        ds.AutomationWorkflowActionFailedEvent.action,
        ds.AutomationWorkflowActionFailedEvent.actionVersion,
        ds.AutomationWorkflowActionFailedEvent.attempts,
    )
def list_trivial_fields_AutomationWorkflowActionOperationStepEvent(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowActionOperationStepEvent type """
    return (
        ds.AutomationWorkflowActionOperationStepEvent.action,
        ds.AutomationWorkflowActionOperationStepEvent.step,
        ds.AutomationWorkflowActionOperationStepEvent.status,
        ds.AutomationWorkflowActionOperationStepEvent.resourceType,
        ds.AutomationWorkflowActionOperationStepEvent.resourceId,
        ds.AutomationWorkflowActionOperationStepEvent.errorCode,
    )
def list_trivial_user_fields_AutomationWorkflowActionOperationStepEvent(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowActionOperationStepEvent type accessible to USER role """
    return (
        ds.AutomationWorkflowActionOperationStepEvent.action,
        ds.AutomationWorkflowActionOperationStepEvent.step,
        ds.AutomationWorkflowActionOperationStepEvent.status,
        ds.AutomationWorkflowActionOperationStepEvent.resourceType,
        ds.AutomationWorkflowActionOperationStepEvent.resourceId,
        ds.AutomationWorkflowActionOperationStepEvent.errorCode,
    )
def list_trivial_fields_AutomationWorkflowWebhookCalledEvent(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowWebhookCalledEvent type """
    return (
        ds.AutomationWorkflowWebhookCalledEvent.action,
        ds.AutomationWorkflowWebhookCalledEvent.attempt,
        ds.AutomationWorkflowWebhookCalledEvent.method,
        ds.AutomationWorkflowWebhookCalledEvent.url,
        ds.AutomationWorkflowWebhookCalledEvent.sent,
        ds.AutomationWorkflowWebhookCalledEvent.status,
        ds.AutomationWorkflowWebhookCalledEvent.durationMs,
    )
def list_trivial_user_fields_AutomationWorkflowWebhookCalledEvent(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowWebhookCalledEvent type accessible to USER role """
    return (
        ds.AutomationWorkflowWebhookCalledEvent.action,
        ds.AutomationWorkflowWebhookCalledEvent.attempt,
        ds.AutomationWorkflowWebhookCalledEvent.method,
        ds.AutomationWorkflowWebhookCalledEvent.url,
        ds.AutomationWorkflowWebhookCalledEvent.sent,
        ds.AutomationWorkflowWebhookCalledEvent.status,
        ds.AutomationWorkflowWebhookCalledEvent.durationMs,
    )
def list_trivial_fields_AutomationWorkflowNotificationSentEvent(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowNotificationSentEvent type """
    return (
        ds.AutomationWorkflowNotificationSentEvent.recipientId,
        ds.AutomationWorkflowNotificationSentEvent.recipientName,
        ds.AutomationWorkflowNotificationSentEvent.recipientEmail,
        ds.AutomationWorkflowNotificationSentEvent.recipientType,
        ds.AutomationWorkflowNotificationSentEvent.channel,
    )
def list_trivial_user_fields_AutomationWorkflowNotificationSentEvent(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowNotificationSentEvent type accessible to USER role """
    return (
        ds.AutomationWorkflowNotificationSentEvent.recipientId,
        ds.AutomationWorkflowNotificationSentEvent.recipientName,
        ds.AutomationWorkflowNotificationSentEvent.recipientEmail,
        ds.AutomationWorkflowNotificationSentEvent.recipientType,
        ds.AutomationWorkflowNotificationSentEvent.channel,
    )
def list_trivial_fields_AutomationWorkflowApprovalRequestedEvent(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowApprovalRequestedEvent type """
    return (
        ds.AutomationWorkflowApprovalRequestedEvent.approvalId,
        ds.AutomationWorkflowApprovalRequestedEvent.recipientId,
        ds.AutomationWorkflowApprovalRequestedEvent.recipientName,
        ds.AutomationWorkflowApprovalRequestedEvent.recipientEmail,
        ds.AutomationWorkflowApprovalRequestedEvent.recipientType,
        ds.AutomationWorkflowApprovalRequestedEvent.channel,
    )
def list_trivial_user_fields_AutomationWorkflowApprovalRequestedEvent(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowApprovalRequestedEvent type accessible to USER role """
    return (
        ds.AutomationWorkflowApprovalRequestedEvent.approvalId,
        ds.AutomationWorkflowApprovalRequestedEvent.recipientId,
        ds.AutomationWorkflowApprovalRequestedEvent.recipientName,
        ds.AutomationWorkflowApprovalRequestedEvent.recipientEmail,
        ds.AutomationWorkflowApprovalRequestedEvent.recipientType,
        ds.AutomationWorkflowApprovalRequestedEvent.channel,
    )
def list_trivial_fields_AutomationWorkflowApprovalDecidedEvent(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowApprovalDecidedEvent type """
    return (
        ds.AutomationWorkflowApprovalDecidedEvent.approvalId,
        ds.AutomationWorkflowApprovalDecidedEvent.decision,
        ds.AutomationWorkflowApprovalDecidedEvent.decidedById,
        ds.AutomationWorkflowApprovalDecidedEvent.decidedByEmail,
        ds.AutomationWorkflowApprovalDecidedEvent.reason,
    )
def list_trivial_user_fields_AutomationWorkflowApprovalDecidedEvent(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowApprovalDecidedEvent type accessible to USER role """
    return (
        ds.AutomationWorkflowApprovalDecidedEvent.approvalId,
        ds.AutomationWorkflowApprovalDecidedEvent.decision,
        ds.AutomationWorkflowApprovalDecidedEvent.decidedById,
        ds.AutomationWorkflowApprovalDecidedEvent.decidedByEmail,
        ds.AutomationWorkflowApprovalDecidedEvent.reason,
    )

# End of file: andromeda/nonpublic/graph/automation_workflow_service.proto

# File: andromeda/nonpublic/graph/provider_service.proto
def list_trivial_fields_ApplicationLicensing(ds: DSLSchema):
    """ List all trivial fields of the ApplicationLicensing type """
    return (
        ds.ApplicationLicensing.licensesCount,
    )
def list_trivial_fields_AppOktaData(ds: DSLSchema):
    """ List all trivial fields of the AppOktaData type """
    return (
        ds.AppOktaData.appCatalogLabel,
        ds.AppOktaData.features,
        ds.AppOktaData.samlMetadata,
        ds.AppOktaData.accessPolicyJson,
        ds.AppOktaData.isPushGroupEnabled,
    )
def list_trivial_fields_AppEntraData(ds: DSLSchema):
    """ List all trivial fields of the AppEntraData type """
    return (
        ds.AppEntraData.displayName,
    )
def list_trivial_fields_IdpApplicationData(ds: DSLSchema):
    """ List all trivial fields of the IdpApplicationData type """
    return (
        ds.IdpApplicationData.signOnMode,
        ds.IdpApplicationData.externalId,
        ds.IdpApplicationData.originUpdatedAt,
        ds.IdpApplicationData.originCreatedAt,
        ds.IdpApplicationData.updatedAt,
    )
def list_trivial_user_fields_IdpApplicationData(ds: DSLSchema):
    """ List trivial fields of the IdpApplicationData type accessible to USER role """
    return (
        ds.IdpApplicationData.externalId,
    )
def list_trivial_fields_ProviderTierData(ds: DSLSchema):
    """ List all trivial fields of the ProviderTierData type """
    return (
        ds.ProviderTierData.id,
        ds.ProviderTierData.name,
        ds.ProviderTierData.description,
    )
def list_trivial_user_fields_ProviderTierData(ds: DSLSchema):
    """ List trivial fields of the ProviderTierData type accessible to USER role """
    return (
        ds.ProviderTierData.id,
        ds.ProviderTierData.name,
        ds.ProviderTierData.description,
    )
def list_trivial_fields_ProviderLogIngestionSummary(ds: DSLSchema):
    """ List all trivial fields of the ProviderLogIngestionSummary type """
    return (
        ds.ProviderLogIngestionSummary.historicalLogIngestionStatus,
        ds.ProviderLogIngestionSummary.historicalLogEarliestLogTime,
        ds.ProviderLogIngestionSummary.historicalLogLatestLogTime,
    )
def list_trivial_fields_Provider(ds: DSLSchema):
    """ List all trivial fields of the Provider type """
    return (
        ds.Provider.id,
        ds.Provider.name,
        ds.Provider.type,
        ds.Provider.category,
        ds.Provider.isPrimaryIdentityProvider,
        ds.Provider.applicationAuthType,
        ds.Provider.contactEmails,
        ds.Provider.risk,
        ds.Provider.riskLevel,
        ds.Provider.isRiskComputed,
        ds.Provider.createDate,
        ds.Provider.scimEnabled,
        ds.Provider.ssoEnabled,
        ds.Provider.mode,
        ds.Provider.numHighRiskHis,
        ds.Provider.recommendationCount,
        ds.Provider.updatedAt,
        ds.Provider.eligibilityMappingsCount,
    )
def list_trivial_user_fields_Provider(ds: DSLSchema):
    """ List trivial fields of the Provider type accessible to USER role """
    return (
        ds.Provider.id,
        ds.Provider.name,
        ds.Provider.type,
        ds.Provider.category,
        ds.Provider.isPrimaryIdentityProvider,
        ds.Provider.risk,
        ds.Provider.mode,
    )
def list_trivial_fields_SupportedNhiTypeData(ds: DSLSchema):
    """ List all trivial fields of the SupportedNhiTypeData type """
    return (
        ds.SupportedNhiTypeData.serviceIdentityType,
    )
def list_trivial_user_fields_SupportedNhiTypeData(ds: DSLSchema):
    """ List trivial fields of the SupportedNhiTypeData type accessible to USER role """
    return (
        ds.SupportedNhiTypeData.serviceIdentityType,
    )
def list_trivial_fields_ProviderSummaryMetadata(ds: DSLSchema):
    """ List all trivial fields of the ProviderSummaryMetadata type """
    return (
        ds.ProviderSummaryMetadata.accountsCount,
        ds.ProviderSummaryMetadata.explicitlyDiscoveredResourcesCount,
        ds.ProviderSummaryMetadata.groupsCount,
        ds.ProviderSummaryMetadata.policiesCount,
        ds.ProviderSummaryMetadata.goodBindingsCount,
        ds.ProviderSummaryMetadata.badBindingsCount,
    )
def list_trivial_fields_CustomAppData(ds: DSLSchema):
    """ List all trivial fields of the CustomAppData type """
    return (
        ds.CustomAppData.inventoryFileId,
        ds.CustomAppData.inventoryFileType,
        ds.CustomAppData.inventoryFileLastUpdated,
        ds.CustomAppData.inventoryFileName,
        ds.CustomAppData.inventoryFileSize,
        ds.CustomAppData.inventoryFileUploadedByIdentityId,
        ds.CustomAppData.translatorFileId,
        ds.CustomAppData.translatorFileType,
        ds.CustomAppData.translatorFileLastUpdated,
        ds.CustomAppData.translatorFileName,
        ds.CustomAppData.translatorFileSize,
        ds.CustomAppData.translatorFileUploadedByIdentityId,
    )
def list_trivial_fields_IdpAppProvidersConnection(ds: DSLSchema):
    """ List all trivial fields of the IdpAppProvidersConnection type """
    return (
    )
def list_trivial_fields_IdpAppProvidersEdge(ds: DSLSchema):
    """ List all trivial fields of the IdpAppProvidersEdge type """
    return (
    )
def list_trivial_fields_IdpAppProvidersSummary(ds: DSLSchema):
    """ List all trivial fields of the IdpAppProvidersSummary type """
    return (
    )
def list_trivial_fields_ParentProviderData(ds: DSLSchema):
    """ List all trivial fields of the ParentProviderData type """
    return (
        ds.ParentProviderData.providerId,
        ds.ParentProviderData.providerName,
        ds.ParentProviderData.accountId,
        ds.ParentProviderData.accountName,
        ds.ParentProviderData.providerType,
    )
def list_trivial_user_fields_ParentProviderData(ds: DSLSchema):
    """ List trivial fields of the ParentProviderData type accessible to USER role """
    return (
        ds.ParentProviderData.providerId,
        ds.ParentProviderData.providerName,
        ds.ParentProviderData.accountId,
        ds.ParentProviderData.accountName,
        ds.ParentProviderData.providerType,
    )
def list_trivial_fields_AssignableServicesConnection(ds: DSLSchema):
    """ List all trivial fields of the AssignableServicesConnection type """
    return (
    )
def list_trivial_fields_AssignableServicesEdge(ds: DSLSchema):
    """ List all trivial fields of the AssignableServicesEdge type """
    return (
    )
def list_trivial_fields_AssignableServiceData(ds: DSLSchema):
    """ List all trivial fields of the AssignableServiceData type """
    return (
        ds.AssignableServiceData.name,
        ds.AssignableServiceData.type,
    )
def list_trivial_fields_LogInventoryRuntimeStatus(ds: DSLSchema):
    """ List all trivial fields of the LogInventoryRuntimeStatus type """
    return (
        ds.LogInventoryRuntimeStatus.statusCode,
        ds.LogInventoryRuntimeStatus.errorMessages,
    )
def list_trivial_fields_HistoricalLogIngestionSummary(ds: DSLSchema):
    """ List all trivial fields of the HistoricalLogIngestionSummary type """
    return (
        ds.HistoricalLogIngestionSummary.lastSuccessfulRunTime,
    )
def list_trivial_fields_RealtimeLogIngestionSummary(ds: DSLSchema):
    """ List all trivial fields of the RealtimeLogIngestionSummary type """
    return (
        ds.RealtimeLogIngestionSummary.lastSuccessfulRunTime,
    )
def list_trivial_fields_LogIngestionSummary(ds: DSLSchema):
    """ List all trivial fields of the LogIngestionSummary type """
    return (
        ds.LogIngestionSummary.earliestLogIngestionTime,
    )
def list_trivial_fields_LogProcessingRuntimeSummary(ds: DSLSchema):
    """ List all trivial fields of the LogProcessingRuntimeSummary type """
    return (
        ds.LogProcessingRuntimeSummary.statusCode,
        ds.LogProcessingRuntimeSummary.errorMessages,
    )
def list_trivial_fields_LogProcessingSummary(ds: DSLSchema):
    """ List all trivial fields of the LogProcessingSummary type """
    return (
        ds.LogProcessingSummary.lastSuccessfulProcessingTime,
    )
def list_trivial_fields_ProviderStatus(ds: DSLSchema):
    """ List all trivial fields of the ProviderStatus type """
    return (
        ds.ProviderStatus.providerId,
        ds.ProviderStatus.lastUpdatedAt,
    )
def list_trivial_fields_DataIssue(ds: DSLSchema):
    """ List all trivial fields of the DataIssue type """
    return (
        ds.DataIssue.category,
        ds.DataIssue.message,
        ds.DataIssue.since,
    )
def list_trivial_fields_SyncAttempt(ds: DSLSchema):
    """ List all trivial fields of the SyncAttempt type """
    return (
        ds.SyncAttempt.startedAt,
        ds.SyncAttempt.endedAt,
        ds.SyncAttempt.outcome,
        ds.SyncAttempt.trigger,
    )
def list_trivial_fields_DataFreshness(ds: DSLSchema):
    """ List all trivial fields of the DataFreshness type """
    return (
        ds.DataFreshness.collectedAt,
        ds.DataFreshness.pendingCollectedAt,
        ds.DataFreshness.processedAt,
        ds.DataFreshness.lastAttemptAt,
        ds.DataFreshness.health,
        ds.DataFreshness.updating,
        ds.DataFreshness.processingStartedAt,
    )
def list_trivial_fields_DataSourceFreshness(ds: DSLSchema):
    """ List all trivial fields of the DataSourceFreshness type """
    return (
        ds.DataSourceFreshness.providerId,
        ds.DataSourceFreshness.providerName,
        ds.DataSourceFreshness.providerType,
    )
def list_trivial_user_fields_DataSourceFreshness(ds: DSLSchema):
    """ List trivial fields of the DataSourceFreshness type accessible to USER role """
    return (
        ds.DataSourceFreshness.providerType,
    )
def list_trivial_fields_TenantDataFreshness(ds: DSLSchema):
    """ List all trivial fields of the TenantDataFreshness type """
    return (
        ds.TenantDataFreshness.collectedAt,
        ds.TenantDataFreshness.processedAt,
        ds.TenantDataFreshness.processingState,
        ds.TenantDataFreshness.health,
        ds.TenantDataFreshness.updating,
        ds.TenantDataFreshness.sourcesTotal,
        ds.TenantDataFreshness.sourcesUpToDate,
        ds.TenantDataFreshness.sourcesNeedingAttention,
        ds.TenantDataFreshness.processingStartedAt,
    )
def list_trivial_fields_InventoryStatus(ds: DSLSchema):
    """ List all trivial fields of the InventoryStatus type """
    return (
        ds.InventoryStatus.status,
        ds.InventoryStatus.lastCompletedWorkflowStartTime,
        ds.InventoryStatus.lastCompletedWorkflowEndTime,
        ds.InventoryStatus.syncMode,
        ds.InventoryStatus.resourceType,
    )
def list_trivial_fields_HistoricalLogProcessingStatus(ds: DSLSchema):
    """ List all trivial fields of the HistoricalLogProcessingStatus type """
    return (
        ds.HistoricalLogProcessingStatus.status,
        ds.HistoricalLogProcessingStatus.lastCompletedWorkflowStartTime,
        ds.HistoricalLogProcessingStatus.lastCompletedWorkflowEndTime,
    )
def list_trivial_fields_RealtimeLogIngestionStatus(ds: DSLSchema):
    """ List all trivial fields of the RealtimeLogIngestionStatus type """
    return (
        ds.RealtimeLogIngestionStatus.statusCode,
        ds.RealtimeLogIngestionStatus.lastSuccessfulTime,
        ds.RealtimeLogIngestionStatus.errorMessages,
    )
def list_trivial_fields_RealtimeLogResolutionStatus(ds: DSLSchema):
    """ List all trivial fields of the RealtimeLogResolutionStatus type """
    return (
        ds.RealtimeLogResolutionStatus.statusCode,
        ds.RealtimeLogResolutionStatus.lastSuccessfulTime,
        ds.RealtimeLogResolutionStatus.errorMessages,
    )
def list_trivial_fields_RealtimeLogProcessingStatus(ds: DSLSchema):
    """ List all trivial fields of the RealtimeLogProcessingStatus type """
    return (
        ds.RealtimeLogProcessingStatus.overallStatus,
    )
def list_trivial_fields_LogPipelineStatus(ds: DSLSchema):
    """ List all trivial fields of the LogPipelineStatus type """
    return (
        ds.LogPipelineStatus.earliestLogIngestionTime,
    )
def list_trivial_fields_TenantInventoryStatus(ds: DSLSchema):
    """ List all trivial fields of the TenantInventoryStatus type """
    return (
        ds.TenantInventoryStatus.status,
    )
def list_trivial_fields_WorkflowDataConnection(ds: DSLSchema):
    """ List all trivial fields of the WorkflowDataConnection type """
    return (
    )
def list_trivial_fields_WorkflowData(ds: DSLSchema):
    """ List all trivial fields of the WorkflowData type """
    return (
        ds.WorkflowData.id,
        ds.WorkflowData.name,
        ds.WorkflowData.status,
        ds.WorkflowData.startTime,
        ds.WorkflowData.endTime,
        ds.WorkflowData.scheduleId,
        ds.WorkflowData.providerId,
        ds.WorkflowData.durationSeconds,
    )
def list_trivial_fields_WorkflowTaskDataConnection(ds: DSLSchema):
    """ List all trivial fields of the WorkflowTaskDataConnection type """
    return (
    )
def list_trivial_fields_WorkflowTaskData(ds: DSLSchema):
    """ List all trivial fields of the WorkflowTaskData type """
    return (
        ds.WorkflowTaskData.id,
        ds.WorkflowTaskData.name,
        ds.WorkflowTaskData.type,
        ds.WorkflowTaskData.status,
        ds.WorkflowTaskData.startTime,
        ds.WorkflowTaskData.endTime,
        ds.WorkflowTaskData.providerId,
        ds.WorkflowTaskData.durationSeconds,
    )
def list_trivial_fields_InventoryMetadataConnection(ds: DSLSchema):
    """ List all trivial fields of the InventoryMetadataConnection type """
    return (
    )
def list_trivial_fields_InventoryMetadataEdge(ds: DSLSchema):
    """ List all trivial fields of the InventoryMetadataEdge type """
    return (
    )
def list_trivial_fields_InventoryMetadataRecord(ds: DSLSchema):
    """ List all trivial fields of the InventoryMetadataRecord type """
    return (
        ds.InventoryMetadataRecord.id,
        ds.InventoryMetadataRecord.correlationId,
        ds.InventoryMetadataRecord.syncStartTime,
        ds.InventoryMetadataRecord.syncEndTime,
        ds.InventoryMetadataRecord.ingestionStatus,
        ds.InventoryMetadataRecord.processingStatus,
        ds.InventoryMetadataRecord.inventorySyncMode,
        ds.InventoryMetadataRecord.fetchedResourceCount,
        ds.InventoryMetadataRecord.lastUpdatedAt,
    )
def list_trivial_fields_InventoryStatisticsConnection(ds: DSLSchema):
    """ List all trivial fields of the InventoryStatisticsConnection type """
    return (
    )
def list_trivial_fields_InventoryStatisticsEdge(ds: DSLSchema):
    """ List all trivial fields of the InventoryStatisticsEdge type """
    return (
    )
def list_trivial_fields_InventoryStatistics(ds: DSLSchema):
    """ List all trivial fields of the InventoryStatistics type """
    return (
        ds.InventoryStatistics.tenantId,
        ds.InventoryStatistics.providerId,
        ds.InventoryStatistics.correlationId,
        ds.InventoryStatistics.resourceCount,
        ds.InventoryStatistics.resourceType,
        ds.InventoryStatistics.batchId,
        ds.InventoryStatistics.syncStartTime,
        ds.InventoryStatistics.syncEndTime,
        ds.InventoryStatistics.inventorySyncMessageType,
        ds.InventoryStatistics.operationType,
    )
def list_trivial_fields_ConnectionHealthResult(ds: DSLSchema):
    """ List all trivial fields of the ConnectionHealthResult type """
    return (
        ds.ConnectionHealthResult.correlationId,
    )
def list_trivial_fields_IngestStatisticsConnection(ds: DSLSchema):
    """ List all trivial fields of the IngestStatisticsConnection type """
    return (
        ds.IngestStatisticsConnection.overallStatus,
    )
def list_trivial_fields_ConnectionHealthScopeEdge(ds: DSLSchema):
    """ List all trivial fields of the ConnectionHealthScopeEdge type """
    return (
    )
def list_trivial_fields_ConnectionHealthScope(ds: DSLSchema):
    """ List all trivial fields of the ConnectionHealthScope type """
    return (
        ds.ConnectionHealthScope.externalScopeId,
        ds.ConnectionHealthScope.status,
    )
def list_trivial_fields_ScopeCheckError(ds: DSLSchema):
    """ List all trivial fields of the ScopeCheckError type """
    return (
        ds.ScopeCheckError.providerResourceInfo,
        ds.ScopeCheckError.errorMessage,
    )
def list_trivial_fields_ConnectionHealthCheckConnection(ds: DSLSchema):
    """ List all trivial fields of the ConnectionHealthCheckConnection type """
    return (
    )
def list_trivial_fields_ConnectionHealthCheckEdge(ds: DSLSchema):
    """ List all trivial fields of the ConnectionHealthCheckEdge type """
    return (
    )
def list_trivial_fields_ConnectionHealthCheck(ds: DSLSchema):
    """ List all trivial fields of the ConnectionHealthCheck type """
    return (
        ds.ConnectionHealthCheck.providerResourceInfo,
        ds.ConnectionHealthCheck.resourceType,
        ds.ConnectionHealthCheck.status,
        ds.ConnectionHealthCheck.errorMessage,
        ds.ConnectionHealthCheck.syncStartTime,
        ds.ConnectionHealthCheck.syncEndTime,
    )
def list_trivial_fields_IngestStatisticsSummary(ds: DSLSchema):
    """ List all trivial fields of the IngestStatisticsSummary type """
    return (
        ds.IngestStatisticsSummary.scopeCount,
    )
def list_trivial_fields_ScopeCountByConnectionCheckStatus(ds: DSLSchema):
    """ List all trivial fields of the ScopeCountByConnectionCheckStatus type """
    return (
        ds.ScopeCountByConnectionCheckStatus.status,
        ds.ScopeCountByConnectionCheckStatus.count,
    )
def list_trivial_fields_ProviderMembersMetadata(ds: DSLSchema):
    """ List all trivial fields of the ProviderMembersMetadata type """
    return (
        ds.ProviderMembersMetadata.configuredUsersCount,
        ds.ProviderMembersMetadata.configuredIdentitiesCount,
        ds.ProviderMembersMetadata.configuredServiceIdentitiesCount,
        ds.ProviderMembersMetadata.activeUsersCount,
        ds.ProviderMembersMetadata.activeIdentitiesCount,
        ds.ProviderMembersMetadata.activeServiceIdentitiesCount,
        ds.ProviderMembersMetadata.inactiveUsersCount,
        ds.ProviderMembersMetadata.inactiveIdentitiesCount,
        ds.ProviderMembersMetadata.inactiveServiceIdentitiesCount,
        ds.ProviderMembersMetadata.loginsByUsersCount,
        ds.ProviderMembersMetadata.loginsByIdentitiesCount,
        ds.ProviderMembersMetadata.loginsByServiceIdentitiesCount,
        ds.ProviderMembersMetadata.successfulLoginsByUsersCount,
        ds.ProviderMembersMetadata.successfulLoginsByIdentitiesCount,
        ds.ProviderMembersMetadata.successfulLoginsByServiceIdentitiesCount,
        ds.ProviderMembersMetadata.failedLoginsByUsersCount,
        ds.ProviderMembersMetadata.failedLoginsByIdentitiesCount,
        ds.ProviderMembersMetadata.failedLoginsByServiceIdentitiesCount,
    )
def list_trivial_fields_ProviderAssignmentsData(ds: DSLSchema):
    """ List all trivial fields of the ProviderAssignmentsData type """
    return (
    )
def list_trivial_fields_ProviderAssignmentsEdge(ds: DSLSchema):
    """ List all trivial fields of the ProviderAssignmentsEdge type """
    return (
    )
def list_trivial_fields_ProviderAssignmentsConnection(ds: DSLSchema):
    """ List all trivial fields of the ProviderAssignmentsConnection type """
    return (
    )
def list_trivial_fields_ProviderResolvedAssignmentsData(ds: DSLSchema):
    """ List all trivial fields of the ProviderResolvedAssignmentsData type """
    return (
    )
def list_trivial_fields_ProviderResolvedAssignmentsEdge(ds: DSLSchema):
    """ List all trivial fields of the ProviderResolvedAssignmentsEdge type """
    return (
    )
def list_trivial_fields_ProviderResolvedAssignmentsConnection(ds: DSLSchema):
    """ List all trivial fields of the ProviderResolvedAssignmentsConnection type """
    return (
    )
def list_trivial_fields_ProviderGroupsConnection(ds: DSLSchema):
    """ List all trivial fields of the ProviderGroupsConnection type """
    return (
    )
def list_trivial_fields_ProviderGroupDataEdge(ds: DSLSchema):
    """ List all trivial fields of the ProviderGroupDataEdge type """
    return (
    )
def list_trivial_fields_ProviderGroupsData(ds: DSLSchema):
    """ List all trivial fields of the ProviderGroupsData type """
    return (
        ds.ProviderGroupsData.providerName,
    )
def list_trivial_fields_ProviderGroupMembers(ds: DSLSchema):
    """ List all trivial fields of the ProviderGroupMembers type """
    return (
    )
def list_trivial_fields_ProvidersGroupedBySignificance(ds: DSLSchema):
    """ List all trivial fields of the ProvidersGroupedBySignificance type """
    return (
        ds.ProvidersGroupedBySignificance.type,
        ds.ProvidersGroupedBySignificance.category,
        ds.ProvidersGroupedBySignificance.count,
    )
def list_trivial_user_fields_ProvidersGroupedBySignificance(ds: DSLSchema):
    """ List trivial fields of the ProvidersGroupedBySignificance type accessible to USER role """
    return (
        ds.ProvidersGroupedBySignificance.type,
        ds.ProvidersGroupedBySignificance.category,
        ds.ProvidersGroupedBySignificance.count,
    )
def list_trivial_fields_ProvidersGroupedByTier(ds: DSLSchema):
    """ List all trivial fields of the ProvidersGroupedByTier type """
    return (
        ds.ProvidersGroupedByTier.tierId,
        ds.ProvidersGroupedByTier.tierName,
        ds.ProvidersGroupedByTier.count,
    )
def list_trivial_user_fields_ProvidersGroupedByTier(ds: DSLSchema):
    """ List trivial fields of the ProvidersGroupedByTier type accessible to USER role """
    return (
        ds.ProvidersGroupedByTier.tierId,
        ds.ProvidersGroupedByTier.tierName,
        ds.ProvidersGroupedByTier.count,
    )
def list_trivial_fields_ProvidersGroupedByAuthType(ds: DSLSchema):
    """ List all trivial fields of the ProvidersGroupedByAuthType type """
    return (
        ds.ProvidersGroupedByAuthType.authType,
        ds.ProvidersGroupedByAuthType.count,
    )
def list_trivial_user_fields_ProvidersGroupedByAuthType(ds: DSLSchema):
    """ List trivial fields of the ProvidersGroupedByAuthType type accessible to USER role """
    return (
        ds.ProvidersGroupedByAuthType.authType,
        ds.ProvidersGroupedByAuthType.count,
    )
def list_trivial_fields_ProvidersSummary(ds: DSLSchema):
    """ List all trivial fields of the ProvidersSummary type """
    return (
    )
def list_trivial_fields_InventorySummary(ds: DSLSchema):
    """ List all trivial fields of the InventorySummary type """
    return (
    )
def list_trivial_fields_ProcessingDetails(ds: DSLSchema):
    """ List all trivial fields of the ProcessingDetails type """
    return (
        ds.ProcessingDetails.lastSuccessfulRun,
    )
def list_trivial_fields_OperationRuntimeStatusData(ds: DSLSchema):
    """ List all trivial fields of the OperationRuntimeStatusData type """
    return (
        ds.OperationRuntimeStatusData.runtimeStatus,
        ds.OperationRuntimeStatusData.errorMessages,
    )
def list_trivial_fields_IngestionDetails(ds: DSLSchema):
    """ List all trivial fields of the IngestionDetails type """
    return (
        ds.IngestionDetails.lastSuccessfulRun,
        ds.IngestionDetails.syncStartTime,
    )
def list_trivial_fields_AccountsConnection(ds: DSLSchema):
    """ List all trivial fields of the AccountsConnection type """
    return (
    )
def list_trivial_fields_AccountEdge(ds: DSLSchema):
    """ List all trivial fields of the AccountEdge type """
    return (
    )
def list_trivial_fields_ProviderPoliciesSummary(ds: DSLSchema):
    """ List all trivial fields of the ProviderPoliciesSummary type """
    return (
    )
def list_trivial_fields_ProviderIdentitiesSummary(ds: DSLSchema):
    """ List all trivial fields of the ProviderIdentitiesSummary type """
    return (
    )
def list_trivial_fields_ProviderServiceIdentitiesSummary(ds: DSLSchema):
    """ List all trivial fields of the ProviderServiceIdentitiesSummary type """
    return (
    )
def list_trivial_fields_ProviderIdentitiesGroupedByBlastRiskLevel(ds: DSLSchema):
    """ List all trivial fields of the ProviderIdentitiesGroupedByBlastRiskLevel type """
    return (
        ds.ProviderIdentitiesGroupedByBlastRiskLevel.blastRiskLevel,
        ds.ProviderIdentitiesGroupedByBlastRiskLevel.count,
    )
def list_trivial_fields_ProviderIdentitiesGroupedByAccessKeysCount(ds: DSLSchema):
    """ List all trivial fields of the ProviderIdentitiesGroupedByAccessKeysCount type """
    return (
        ds.ProviderIdentitiesGroupedByAccessKeysCount.singleAccessKeyCount,
        ds.ProviderIdentitiesGroupedByAccessKeysCount.multipleAccessKeysCount,
    )
def list_trivial_fields_ProviderIdentitiesGroupedByBlastRiskLevelAndHrType(ds: DSLSchema):
    """ List all trivial fields of the ProviderIdentitiesGroupedByBlastRiskLevelAndHrType type """
    return (
        ds.ProviderIdentitiesGroupedByBlastRiskLevelAndHrType.hrType,
        ds.ProviderIdentitiesGroupedByBlastRiskLevelAndHrType.blastRiskLevel,
        ds.ProviderIdentitiesGroupedByBlastRiskLevelAndHrType.count,
    )
def list_trivial_fields_ProviderIdentitiesGroupedByHighBlastRiskIdentitiesChanges(ds: DSLSchema):
    """ List all trivial fields of the ProviderIdentitiesGroupedByHighBlastRiskIdentitiesChanges type """
    return (
        ds.ProviderIdentitiesGroupedByHighBlastRiskIdentitiesChanges.changeType,
        ds.ProviderIdentitiesGroupedByHighBlastRiskIdentitiesChanges.count,
    )
def list_trivial_fields_ProviderIdentitiesGroupedByBlastRiskLevelAndServiceIdentityType(ds: DSLSchema):
    """ List all trivial fields of the ProviderIdentitiesGroupedByBlastRiskLevelAndServiceIdentityType type """
    return (
        ds.ProviderIdentitiesGroupedByBlastRiskLevelAndServiceIdentityType.serviceIdentityType,
        ds.ProviderIdentitiesGroupedByBlastRiskLevelAndServiceIdentityType.blastRiskLevel,
        ds.ProviderIdentitiesGroupedByBlastRiskLevelAndServiceIdentityType.count,
    )
def list_trivial_fields_ProviderIdentitiesGroupedBySignificance(ds: DSLSchema):
    """ List all trivial fields of the ProviderIdentitiesGroupedBySignificance type """
    return (
        ds.ProviderIdentitiesGroupedBySignificance.significance,
        ds.ProviderIdentitiesGroupedBySignificance.count,
        ds.ProviderIdentitiesGroupedBySignificance.acceptedCount,
    )
def list_trivial_fields_ProviderServiceIdentitiesGroupedBySignificance(ds: DSLSchema):
    """ List all trivial fields of the ProviderServiceIdentitiesGroupedBySignificance type """
    return (
        ds.ProviderServiceIdentitiesGroupedBySignificance.significance,
        ds.ProviderServiceIdentitiesGroupedBySignificance.count,
        ds.ProviderServiceIdentitiesGroupedBySignificance.acceptedCount,
    )
def list_trivial_fields_ScimPushGroupRoleData(ds: DSLSchema):
    """ List all trivial fields of the ScimPushGroupRoleData type """
    return (
    )
def list_trivial_fields_Policy(ds: DSLSchema):
    """ List all trivial fields of the Policy type """
    return (
        ds.Policy.id,
        ds.Policy.name,
        ds.Policy.providerId,
        ds.Policy.data,
        ds.Policy.isLsp,
        ds.Policy.isDisabled,
        ds.Policy.policyData,
        ds.Policy.accountId,
        ds.Policy.policyType,
        ds.Policy.policyDescription,
        ds.Policy.hasAdminPermissions,
        ds.Policy.accountName,
        ds.Policy.externalId,
        ds.Policy.accountMode,
        ds.Policy.updatedAt,
        ds.Policy.originCreatedAt,
        ds.Policy.originUpdatedAt,
        ds.Policy.blastRisk,
        ds.Policy.blastRiskLevel,
        ds.Policy.isBlastRiskComputed,
    )
def list_trivial_user_fields_Policy(ds: DSLSchema):
    """ List trivial fields of the Policy type accessible to USER role """
    return (
        ds.Policy.id,
        ds.Policy.name,
        ds.Policy.providerId,
        ds.Policy.policyType,
        ds.Policy.externalId,
        ds.Policy.blastRisk,
        ds.Policy.blastRiskLevel,
    )
def list_trivial_fields_PolicyMetadataInfo(ds: DSLSchema):
    """ List all trivial fields of the PolicyMetadataInfo type """
    return (
        ds.PolicyMetadataInfo.incomingLateralTrustCount,
        ds.PolicyMetadataInfo.outgoingLateralTrustCount,
    )
def list_trivial_fields_License(ds: DSLSchema):
    """ List all trivial fields of the License type """
    return (
        ds.License.licenseId,
        ds.License.licenseName,
        ds.License.licenseType,
    )
def list_trivial_fields_PoliciesConnection(ds: DSLSchema):
    """ List all trivial fields of the PoliciesConnection type """
    return (
    )
def list_trivial_fields_PolicyEdge(ds: DSLSchema):
    """ List all trivial fields of the PolicyEdge type """
    return (
    )
def list_trivial_fields_ProviderIdentitiesConnection(ds: DSLSchema):
    """ List all trivial fields of the ProviderIdentitiesConnection type """
    return (
    )
def list_trivial_fields_ProviderIdentityEdge(ds: DSLSchema):
    """ List all trivial fields of the ProviderIdentityEdge type """
    return (
    )
def list_trivial_fields_ProviderServiceIdentitiesConnection(ds: DSLSchema):
    """ List all trivial fields of the ProviderServiceIdentitiesConnection type """
    return (
        ds.ProviderServiceIdentitiesConnection.serviceIdentityIds,
    )
def list_trivial_fields_ProviderServiceIdentityEdge(ds: DSLSchema):
    """ List all trivial fields of the ProviderServiceIdentityEdge type """
    return (
    )
def list_trivial_fields_AssignableGroupsConnection(ds: DSLSchema):
    """ List all trivial fields of the AssignableGroupsConnection type """
    return (
    )
def list_trivial_fields_AssignableGroupDataEdge(ds: DSLSchema):
    """ List all trivial fields of the AssignableGroupDataEdge type """
    return (
    )
def list_trivial_fields_AssignableGroup(ds: DSLSchema):
    """ List all trivial fields of the AssignableGroup type """
    return (
    )
def list_trivial_fields_AssignableUserDataConnection(ds: DSLSchema):
    """ List all trivial fields of the AssignableUserDataConnection type """
    return (
    )
def list_trivial_fields_AssignableUserDataEdge(ds: DSLSchema):
    """ List all trivial fields of the AssignableUserDataEdge type """
    return (
    )
def list_trivial_fields_AssignableUserData(ds: DSLSchema):
    """ List all trivial fields of the AssignableUserData type """
    return (
    )
def list_trivial_fields_ProviderAccessKeyData(ds: DSLSchema):
    """ List all trivial fields of the ProviderAccessKeyData type """
    return (
        ds.ProviderAccessKeyData.id,
        ds.ProviderAccessKeyData.keyId,
        ds.ProviderAccessKeyData.name,
        ds.ProviderAccessKeyData.createdAt,
        ds.ProviderAccessKeyData.lastUsed,
        ds.ProviderAccessKeyData.keyRotationPastDueDays,
        ds.ProviderAccessKeyData.keyRotationDueAt,
        ds.ProviderAccessKeyData.status,
        ds.ProviderAccessKeyData.userId,
        ds.ProviderAccessKeyData.userType,
        ds.ProviderAccessKeyData.principalId,
        ds.ProviderAccessKeyData.providerId,
        ds.ProviderAccessKeyData.accountId,
        ds.ProviderAccessKeyData.keyType,
        ds.ProviderAccessKeyData.expiresAt,
        ds.ProviderAccessKeyData.hasExpiry,
        ds.ProviderAccessKeyData.expirySupported,
        ds.ProviderAccessKeyData.isMarkedForDecommissioning,
        ds.ProviderAccessKeyData.markedForDecommissioningAt,
        ds.ProviderAccessKeyData.deactivatedAt,
        ds.ProviderAccessKeyData.secretFingerprint,
        ds.ProviderAccessKeyData.secretRef,
        ds.ProviderAccessKeyData.secretName,
    )
def list_trivial_user_fields_ProviderAccessKeyData(ds: DSLSchema):
    """ List trivial fields of the ProviderAccessKeyData type accessible to USER role """
    return (
        ds.ProviderAccessKeyData.id,
        ds.ProviderAccessKeyData.keyId,
        ds.ProviderAccessKeyData.name,
        ds.ProviderAccessKeyData.createdAt,
        ds.ProviderAccessKeyData.lastUsed,
        ds.ProviderAccessKeyData.keyRotationPastDueDays,
        ds.ProviderAccessKeyData.keyRotationDueAt,
        ds.ProviderAccessKeyData.status,
        ds.ProviderAccessKeyData.keyType,
        ds.ProviderAccessKeyData.expiresAt,
        ds.ProviderAccessKeyData.hasExpiry,
        ds.ProviderAccessKeyData.expirySupported,
        ds.ProviderAccessKeyData.isMarkedForDecommissioning,
        ds.ProviderAccessKeyData.markedForDecommissioningAt,
        ds.ProviderAccessKeyData.deactivatedAt,
        ds.ProviderAccessKeyData.secretFingerprint,
        ds.ProviderAccessKeyData.secretRef,
        ds.ProviderAccessKeyData.secretName,
    )
def list_trivial_fields_ProviderAccessKeysConnection(ds: DSLSchema):
    """ List all trivial fields of the ProviderAccessKeysConnection type """
    return (
    )
def list_trivial_fields_ProviderAccessKeyEdge(ds: DSLSchema):
    """ List all trivial fields of the ProviderAccessKeyEdge type """
    return (
    )
def list_trivial_fields_ProviderIdentityGroupedByMetadata(ds: DSLSchema):
    """ List all trivial fields of the ProviderIdentityGroupedByMetadata type """
    return (
    )
def list_trivial_fields_ProvidersGroupedByCategoryAndType(ds: DSLSchema):
    """ List all trivial fields of the ProvidersGroupedByCategoryAndType type """
    return (
        ds.ProvidersGroupedByCategoryAndType.type,
        ds.ProvidersGroupedByCategoryAndType.category,
        ds.ProvidersGroupedByCategoryAndType.count,
    )
def list_trivial_user_fields_ProvidersGroupedByCategoryAndType(ds: DSLSchema):
    """ List trivial fields of the ProvidersGroupedByCategoryAndType type accessible to USER role """
    return (
        ds.ProvidersGroupedByCategoryAndType.type,
        ds.ProvidersGroupedByCategoryAndType.category,
        ds.ProvidersGroupedByCategoryAndType.count,
    )
def list_trivial_fields_ProvidersGroupedByCategory(ds: DSLSchema):
    """ List all trivial fields of the ProvidersGroupedByCategory type """
    return (
        ds.ProvidersGroupedByCategory.category,
        ds.ProvidersGroupedByCategory.count,
    )
def list_trivial_user_fields_ProvidersGroupedByCategory(ds: DSLSchema):
    """ List trivial fields of the ProvidersGroupedByCategory type accessible to USER role """
    return (
        ds.ProvidersGroupedByCategory.category,
        ds.ProvidersGroupedByCategory.count,
    )
def list_trivial_fields_ProviderTiersConnection(ds: DSLSchema):
    """ List all trivial fields of the ProviderTiersConnection type """
    return (
    )
def list_trivial_fields_ProviderTiersEdge(ds: DSLSchema):
    """ List all trivial fields of the ProviderTiersEdge type """
    return (
    )
def list_trivial_fields_ProviderTierNode(ds: DSLSchema):
    """ List all trivial fields of the ProviderTierNode type """
    return (
        ds.ProviderTierNode.id,
        ds.ProviderTierNode.name,
        ds.ProviderTierNode.description,
        ds.ProviderTierNode.priority,
    )
def list_trivial_fields_ProviderConfiguredAssignment(ds: DSLSchema):
    """ List all trivial fields of the ProviderConfiguredAssignment type """
    return (
        ds.ProviderConfiguredAssignment.principalType,
        ds.ProviderConfiguredAssignment.principalId,
        ds.ProviderConfiguredAssignment.principalName,
        ds.ProviderConfiguredAssignment.principalIdentityId,
        ds.ProviderConfiguredAssignment.principalExternalId,
        ds.ProviderConfiguredAssignment.principalClientId,
        ds.ProviderConfiguredAssignment.accountId,
        ds.ProviderConfiguredAssignment.accountName,
        ds.ProviderConfiguredAssignment.accountMode,
        ds.ProviderConfiguredAssignment.roleId,
        ds.ProviderConfiguredAssignment.roleName,
        ds.ProviderConfiguredAssignment.roleType,
        ds.ProviderConfiguredAssignment.assignmentType,
        ds.ProviderConfiguredAssignment.isAndromedaManaged,
        ds.ProviderConfiguredAssignment.isCrossAccount,
        ds.ProviderConfiguredAssignment.scopeId,
        ds.ProviderConfiguredAssignment.scopeType,
        ds.ProviderConfiguredAssignment.blastRisk,
        ds.ProviderConfiguredAssignment.updatedAt,
        ds.ProviderConfiguredAssignment.originCreatedAt,
        ds.ProviderConfiguredAssignment.originUpdatedAt,
    )
def list_trivial_user_fields_ProviderConfiguredAssignment(ds: DSLSchema):
    """ List trivial fields of the ProviderConfiguredAssignment type accessible to USER role """
    return (
        ds.ProviderConfiguredAssignment.principalType,
        ds.ProviderConfiguredAssignment.principalId,
        ds.ProviderConfiguredAssignment.principalName,
        ds.ProviderConfiguredAssignment.principalIdentityId,
        ds.ProviderConfiguredAssignment.principalExternalId,
        ds.ProviderConfiguredAssignment.principalClientId,
        ds.ProviderConfiguredAssignment.accountId,
        ds.ProviderConfiguredAssignment.accountName,
        ds.ProviderConfiguredAssignment.accountMode,
        ds.ProviderConfiguredAssignment.roleId,
        ds.ProviderConfiguredAssignment.roleName,
        ds.ProviderConfiguredAssignment.roleType,
        ds.ProviderConfiguredAssignment.assignmentType,
        ds.ProviderConfiguredAssignment.isAndromedaManaged,
        ds.ProviderConfiguredAssignment.isCrossAccount,
        ds.ProviderConfiguredAssignment.scopeId,
        ds.ProviderConfiguredAssignment.scopeType,
        ds.ProviderConfiguredAssignment.blastRisk,
        ds.ProviderConfiguredAssignment.updatedAt,
        ds.ProviderConfiguredAssignment.originCreatedAt,
        ds.ProviderConfiguredAssignment.originUpdatedAt,
    )
def list_trivial_fields_ConfiguredAssignmentUsageData(ds: DSLSchema):
    """ List all trivial fields of the ConfiguredAssignmentUsageData type """
    return (
    )
def list_trivial_fields_ProviderConfiguredAssignmentConnection(ds: DSLSchema):
    """ List all trivial fields of the ProviderConfiguredAssignmentConnection type """
    return (
    )
def list_trivial_fields_ProviderConfiguredAssignmentEdge(ds: DSLSchema):
    """ List all trivial fields of the ProviderConfiguredAssignmentEdge type """
    return (
    )
def list_trivial_fields_ConfiguredAssignmentsGroupedBySignificance(ds: DSLSchema):
    """ List all trivial fields of the ConfiguredAssignmentsGroupedBySignificance type """
    return (
        ds.ConfiguredAssignmentsGroupedBySignificance.significance,
        ds.ConfiguredAssignmentsGroupedBySignificance.count,
    )
def list_trivial_fields_ConfiguredAssignmentsGroupedByPrincipalType(ds: DSLSchema):
    """ List all trivial fields of the ConfiguredAssignmentsGroupedByPrincipalType type """
    return (
        ds.ConfiguredAssignmentsGroupedByPrincipalType.principalType,
        ds.ConfiguredAssignmentsGroupedByPrincipalType.count,
    )
def list_trivial_fields_ConfiguredAssignmentsGroupedByScopeAndPrincipal(ds: DSLSchema):
    """ List all trivial fields of the ConfiguredAssignmentsGroupedByScopeAndPrincipal type """
    return (
        ds.ConfiguredAssignmentsGroupedByScopeAndPrincipal.scopeType,
        ds.ConfiguredAssignmentsGroupedByScopeAndPrincipal.totalCount,
    )
def list_trivial_fields_ConfiguredAssignmentsGroupedByScope(ds: DSLSchema):
    """ List all trivial fields of the ConfiguredAssignmentsGroupedByScope type """
    return (
        ds.ConfiguredAssignmentsGroupedByScope.count,
    )
def list_trivial_fields_ConfiguredAssignmentsGroupedByRoleName(ds: DSLSchema):
    """ List all trivial fields of the ConfiguredAssignmentsGroupedByRoleName type """
    return (
        ds.ConfiguredAssignmentsGroupedByRoleName.roleName,
        ds.ConfiguredAssignmentsGroupedByRoleName.roleId,
        ds.ConfiguredAssignmentsGroupedByRoleName.count,
    )
def list_trivial_fields_GroupEffectiveAssignmentsSummary(ds: DSLSchema):
    """ List all trivial fields of the GroupEffectiveAssignmentsSummary type """
    return (
    )
def list_trivial_fields_ConfiguredAssignmentsSummary(ds: DSLSchema):
    """ List all trivial fields of the ConfiguredAssignmentsSummary type """
    return (
        ds.ConfiguredAssignmentsSummary.totalAssignments,
    )
def list_trivial_fields_ProvidersEdge(ds: DSLSchema):
    """ List all trivial fields of the ProvidersEdge type """
    return (
    )
def list_trivial_fields_Providers(ds: DSLSchema):
    """ List all trivial fields of the Providers type """
    return (
    )
def list_trivial_fields_ProviderLocationsConnection(ds: DSLSchema):
    """ List all trivial fields of the ProviderLocationsConnection type """
    return (
    )
def list_trivial_fields_ProviderLocationEdge(ds: DSLSchema):
    """ List all trivial fields of the ProviderLocationEdge type """
    return (
    )
def list_trivial_fields_ProviderLocationNode(ds: DSLSchema):
    """ List all trivial fields of the ProviderLocationNode type """
    return (
        ds.ProviderLocationNode.city,
        ds.ProviderLocationNode.country,
        ds.ProviderLocationNode.locationStatus,
        ds.ProviderLocationNode.identityCount,
        ds.ProviderLocationNode.firstSeen,
        ds.ProviderLocationNode.lastSeen,
        ds.ProviderLocationNode.latitude,
        ds.ProviderLocationNode.longitude,
        ds.ProviderLocationNode.trustedIdentityCount,
    )

# End of file: andromeda/nonpublic/graph/provider_service.proto

# File: andromeda/nonpublic/graph/agent_access_policy_usage_service.proto
def list_trivial_fields_AgentAccessPolicyUsageSummariesResponse(ds: DSLSchema):
    """ List all trivial fields of the AgentAccessPolicyUsageSummariesResponse type """
    return (
        ds.AgentAccessPolicyUsageSummariesResponse.windowStart,
        ds.AgentAccessPolicyUsageSummariesResponse.dataSince,
    )
def list_trivial_fields_AgentAccessPolicyUsageResponse(ds: DSLSchema):
    """ List all trivial fields of the AgentAccessPolicyUsageResponse type """
    return (
        ds.AgentAccessPolicyUsageResponse.unusedResourceScopes,
        ds.AgentAccessPolicyUsageResponse.windowStart,
        ds.AgentAccessPolicyUsageResponse.dataSince,
    )
def list_trivial_fields_AgentAccessPolicyUsageSummary(ds: DSLSchema):
    """ List all trivial fields of the AgentAccessPolicyUsageSummary type """
    return (
        ds.AgentAccessPolicyUsageSummary.policyId,
        ds.AgentAccessPolicyUsageSummary.policyName,
        ds.AgentAccessPolicyUsageSummary.applicationId,
        ds.AgentAccessPolicyUsageSummary.callCount,
        ds.AgentAccessPolicyUsageSummary.allowedCount,
        ds.AgentAccessPolicyUsageSummary.deniedCount,
        ds.AgentAccessPolicyUsageSummary.jitCount,
        ds.AgentAccessPolicyUsageSummary.lastUsed,
        ds.AgentAccessPolicyUsageSummary.toolsGranted,
        ds.AgentAccessPolicyUsageSummary.toolsUsed,
        ds.AgentAccessPolicyUsageSummary.bindingsTotal,
        ds.AgentAccessPolicyUsageSummary.bindingsUsed,
        ds.AgentAccessPolicyUsageSummary.distinctAgents,
        ds.AgentAccessPolicyUsageSummary.unused,
        ds.AgentAccessPolicyUsageSummary.origin,
    )
def list_trivial_fields_AgentAccessPolicyToolUsage(ds: DSLSchema):
    """ List all trivial fields of the AgentAccessPolicyToolUsage type """
    return (
        ds.AgentAccessPolicyToolUsage.toolName,
        ds.AgentAccessPolicyToolUsage.granted,
        ds.AgentAccessPolicyToolUsage.effect,
        ds.AgentAccessPolicyToolUsage.callCount,
        ds.AgentAccessPolicyToolUsage.allowedCount,
        ds.AgentAccessPolicyToolUsage.deniedCount,
        ds.AgentAccessPolicyToolUsage.jitCount,
        ds.AgentAccessPolicyToolUsage.lastUsed,
        ds.AgentAccessPolicyToolUsage.unused,
    )
def list_trivial_fields_AgentAccessPolicyBindingUsage(ds: DSLSchema):
    """ List all trivial fields of the AgentAccessPolicyBindingUsage type """
    return (
        ds.AgentAccessPolicyBindingUsage.bindingId,
        ds.AgentAccessPolicyBindingUsage.agentId,
        ds.AgentAccessPolicyBindingUsage.agentGroupId,
        ds.AgentAccessPolicyBindingUsage.userGroupId,
        ds.AgentAccessPolicyBindingUsage.callCount,
        ds.AgentAccessPolicyBindingUsage.allowedCount,
        ds.AgentAccessPolicyBindingUsage.deniedCount,
        ds.AgentAccessPolicyBindingUsage.jitCount,
        ds.AgentAccessPolicyBindingUsage.lastUsed,
        ds.AgentAccessPolicyBindingUsage.distinctAgents,
        ds.AgentAccessPolicyBindingUsage.unused,
    )
def list_trivial_fields_AgentAccessPolicyResourceUsage(ds: DSLSchema):
    """ List all trivial fields of the AgentAccessPolicyResourceUsage type """
    return (
        ds.AgentAccessPolicyResourceUsage.resourcePath,
        ds.AgentAccessPolicyResourceUsage.withinPolicyScope,
        ds.AgentAccessPolicyResourceUsage.callCount,
        ds.AgentAccessPolicyResourceUsage.allowedCount,
        ds.AgentAccessPolicyResourceUsage.deniedCount,
        ds.AgentAccessPolicyResourceUsage.jitCount,
        ds.AgentAccessPolicyResourceUsage.lastUsed,
    )

# End of file: andromeda/nonpublic/graph/agent_access_policy_usage_service.proto

# File: andromeda/nonpublic/graph/tenant_service.proto
def list_trivial_fields_TenantFeatureData(ds: DSLSchema):
    """ List all trivial fields of the TenantFeatureData type """
    return (
        ds.TenantFeatureData.type,
        ds.TenantFeatureData.status,
    )
def list_trivial_user_fields_TenantFeatureData(ds: DSLSchema):
    """ List trivial fields of the TenantFeatureData type accessible to USER role """
    return (
        ds.TenantFeatureData.type,
        ds.TenantFeatureData.status,
    )
def list_trivial_fields_PrimaryIdentityProviderEdge(ds: DSLSchema):
    """ List all trivial fields of the PrimaryIdentityProviderEdge type """
    return (
    )
def list_trivial_fields_PrimaryIdentityProvidersConnection(ds: DSLSchema):
    """ List all trivial fields of the PrimaryIdentityProvidersConnection type """
    return (
    )
def list_trivial_fields_SecondaryIdentityProviderEdge(ds: DSLSchema):
    """ List all trivial fields of the SecondaryIdentityProviderEdge type """
    return (
        ds.SecondaryIdentityProviderEdge.priority,
    )
def list_trivial_fields_SecondaryIdentityProvidersConnection(ds: DSLSchema):
    """ List all trivial fields of the SecondaryIdentityProvidersConnection type """
    return (
    )
def list_trivial_fields_InsightThresholds(ds: DSLSchema):
    """ List all trivial fields of the InsightThresholds type """
    return (
        ds.InsightThresholds.maxHiWithAdminPrivileges,
        ds.InsightThresholds.maxNhiWithAdminPrivileges,
        ds.InsightThresholds.maxHiWithHighBlastRisk,
        ds.InsightThresholds.maxNhiWithHighBlastRisk,
    )
def list_trivial_user_fields_InsightThresholds(ds: DSLSchema):
    """ List trivial fields of the InsightThresholds type accessible to USER role """
    return (
        ds.InsightThresholds.maxHiWithAdminPrivileges,
        ds.InsightThresholds.maxNhiWithAdminPrivileges,
        ds.InsightThresholds.maxHiWithHighBlastRisk,
        ds.InsightThresholds.maxNhiWithHighBlastRisk,
    )
def list_trivial_fields_TenantSettings(ds: DSLSchema):
    """ List all trivial fields of the TenantSettings type """
    return (
        ds.TenantSettings.isJitRequestJustificationRequired,
        ds.TenantSettings.hidePeekViewForReviewers,
        ds.TenantSettings.hidePeekViewForResources,
        ds.TenantSettings.conversationalAiDisabled,
        ds.TenantSettings.logoUrl,
        ds.TenantSettings.displayName,
    )
def list_trivial_user_fields_TenantSettings(ds: DSLSchema):
    """ List trivial fields of the TenantSettings type accessible to USER role """
    return (
        ds.TenantSettings.isJitRequestJustificationRequired,
        ds.TenantSettings.hidePeekViewForReviewers,
        ds.TenantSettings.hidePeekViewForResources,
        ds.TenantSettings.conversationalAiDisabled,
        ds.TenantSettings.logoUrl,
        ds.TenantSettings.displayName,
    )
def list_trivial_fields_SkippedSignificanceEnum(ds: DSLSchema):
    """ List all trivial fields of the SkippedSignificanceEnum type """
    return (
        ds.SkippedSignificanceEnum.enumName,
        ds.SkippedSignificanceEnum.values,
    )
def list_trivial_user_fields_SkippedSignificanceEnum(ds: DSLSchema):
    """ List trivial fields of the SkippedSignificanceEnum type accessible to USER role """
    return (
        ds.SkippedSignificanceEnum.enumName,
        ds.SkippedSignificanceEnum.values,
    )
def list_trivial_fields_TenantBranding(ds: DSLSchema):
    """ List all trivial fields of the TenantBranding type """
    return (
        ds.TenantBranding.logoUrl,
        ds.TenantBranding.darkLogoUrl,
        ds.TenantBranding.displayName,
    )
def list_trivial_user_fields_TenantBranding(ds: DSLSchema):
    """ List trivial fields of the TenantBranding type accessible to USER role """
    return (
        ds.TenantBranding.logoUrl,
        ds.TenantBranding.darkLogoUrl,
        ds.TenantBranding.displayName,
    )
def list_trivial_fields_ConversationalAiConfiguration(ds: DSLSchema):
    """ List all trivial fields of the ConversationalAiConfiguration type """
    return (
        ds.ConversationalAiConfiguration.disabled,
        ds.ConversationalAiConfiguration.userMergeAndClassificationContext,
        ds.ConversationalAiConfiguration.termsAcceptedAt,
        ds.ConversationalAiConfiguration.termsAcceptedByIdentityName,
        ds.ConversationalAiConfiguration.termsAcceptedByIdentityEmail,
    )
def list_trivial_user_fields_ConversationalAiConfiguration(ds: DSLSchema):
    """ List trivial fields of the ConversationalAiConfiguration type accessible to USER role """
    return (
        ds.ConversationalAiConfiguration.disabled,
    )
def list_trivial_fields_TenantData(ds: DSLSchema):
    """ List all trivial fields of the TenantData type """
    return (
        ds.TenantData.tenantId,
        ds.TenantData.status,
    )
def list_trivial_user_fields_TenantData(ds: DSLSchema):
    """ List trivial fields of the TenantData type accessible to USER role """
    return (
        ds.TenantData.tenantId,
    )
def list_trivial_fields_TenantSummary(ds: DSLSchema):
    """ List all trivial fields of the TenantSummary type """
    return (
        ds.TenantSummary.numScopesWithTooManyAdminHi,
        ds.TenantSummary.numScopesWithTooManyAdminNhi,
        ds.TenantSummary.numScopesWithTooManyHighRiskHi,
        ds.TenantSummary.numScopesWithTooManyHighRiskNhi,
    )
def list_trivial_user_fields_TenantSummary(ds: DSLSchema):
    """ List trivial fields of the TenantSummary type accessible to USER role """
    return (
        ds.TenantSummary.numScopesWithTooManyAdminHi,
        ds.TenantSummary.numScopesWithTooManyAdminNhi,
        ds.TenantSummary.numScopesWithTooManyHighRiskHi,
        ds.TenantSummary.numScopesWithTooManyHighRiskNhi,
    )
def list_trivial_fields_TenantOpsInsightData(ds: DSLSchema):
    """ List all trivial fields of the TenantOpsInsightData type """
    return (
        ds.TenantOpsInsightData.type,
        ds.TenantOpsInsightData.category,
    )
def list_trivial_user_fields_TenantOpsInsightData(ds: DSLSchema):
    """ List trivial fields of the TenantOpsInsightData type accessible to USER role """
    return (
        ds.TenantOpsInsightData.type,
        ds.TenantOpsInsightData.category,
    )
def list_trivial_fields_NotificationTemplateEdge(ds: DSLSchema):
    """ List all trivial fields of the NotificationTemplateEdge type """
    return (
    )
def list_trivial_fields_NotificationTemplateConnection(ds: DSLSchema):
    """ List all trivial fields of the NotificationTemplateConnection type """
    return (
    )
def list_trivial_fields_TenantDataProcessingStatus(ds: DSLSchema):
    """ List all trivial fields of the TenantDataProcessingStatus type """
    return (
    )
def list_trivial_fields_PartitionSummary(ds: DSLSchema):
    """ List all trivial fields of the PartitionSummary type """
    return (
        ds.PartitionSummary.hiCount,
        ds.PartitionSummary.nhiCount,
        ds.PartitionSummary.providersCount,
        ds.PartitionSummary.numScopesWithTooManyAdminHi,
        ds.PartitionSummary.numScopesWithTooManyAdminNhi,
        ds.PartitionSummary.numScopesWithTooManyHighRiskHi,
        ds.PartitionSummary.numScopesWithTooManyHighRiskNhi,
    )
def list_trivial_fields_PartitionData(ds: DSLSchema):
    """ List all trivial fields of the PartitionData type """
    return (
        ds.PartitionData.id,
        ds.PartitionData.name,
    )
def list_trivial_fields_PartitionEdge(ds: DSLSchema):
    """ List all trivial fields of the PartitionEdge type """
    return (
    )
def list_trivial_fields_PartitionsConnection(ds: DSLSchema):
    """ List all trivial fields of the PartitionsConnection type """
    return (
    )
def list_trivial_fields_DepartmentDataConnection(ds: DSLSchema):
    """ List all trivial fields of the DepartmentDataConnection type """
    return (
    )
def list_trivial_fields_DepartmentDataEdge(ds: DSLSchema):
    """ List all trivial fields of the DepartmentDataEdge type """
    return (
    )
def list_trivial_fields_DepartmentData(ds: DSLSchema):
    """ List all trivial fields of the DepartmentData type """
    return (
        ds.DepartmentData.department,
    )
def list_trivial_user_fields_DepartmentData(ds: DSLSchema):
    """ List trivial fields of the DepartmentData type accessible to USER role """
    return (
        ds.DepartmentData.department,
    )
def list_trivial_fields_CityDataConnection(ds: DSLSchema):
    """ List all trivial fields of the CityDataConnection type """
    return (
    )
def list_trivial_fields_CityDataEdge(ds: DSLSchema):
    """ List all trivial fields of the CityDataEdge type """
    return (
    )
def list_trivial_fields_CityData(ds: DSLSchema):
    """ List all trivial fields of the CityData type """
    return (
        ds.CityData.city,
    )
def list_trivial_user_fields_CityData(ds: DSLSchema):
    """ List trivial fields of the CityData type accessible to USER role """
    return (
        ds.CityData.city,
    )
def list_trivial_fields_StateDataConnection(ds: DSLSchema):
    """ List all trivial fields of the StateDataConnection type """
    return (
    )
def list_trivial_fields_StateDataEdge(ds: DSLSchema):
    """ List all trivial fields of the StateDataEdge type """
    return (
    )
def list_trivial_fields_StateData(ds: DSLSchema):
    """ List all trivial fields of the StateData type """
    return (
        ds.StateData.state,
    )
def list_trivial_user_fields_StateData(ds: DSLSchema):
    """ List trivial fields of the StateData type accessible to USER role """
    return (
        ds.StateData.state,
    )
def list_trivial_fields_CountryDataConnection(ds: DSLSchema):
    """ List all trivial fields of the CountryDataConnection type """
    return (
    )
def list_trivial_fields_CountryDataEdge(ds: DSLSchema):
    """ List all trivial fields of the CountryDataEdge type """
    return (
    )
def list_trivial_fields_CountryData(ds: DSLSchema):
    """ List all trivial fields of the CountryData type """
    return (
        ds.CountryData.country,
    )
def list_trivial_user_fields_CountryData(ds: DSLSchema):
    """ List trivial fields of the CountryData type accessible to USER role """
    return (
        ds.CountryData.country,
    )
def list_trivial_fields_TitleDataConnection(ds: DSLSchema):
    """ List all trivial fields of the TitleDataConnection type """
    return (
    )
def list_trivial_fields_TitleDataEdge(ds: DSLSchema):
    """ List all trivial fields of the TitleDataEdge type """
    return (
    )
def list_trivial_fields_TitleData(ds: DSLSchema):
    """ List all trivial fields of the TitleData type """
    return (
        ds.TitleData.title,
    )
def list_trivial_user_fields_TitleData(ds: DSLSchema):
    """ List trivial fields of the TitleData type accessible to USER role """
    return (
        ds.TitleData.title,
    )
def list_trivial_fields_CompanyDataConnection(ds: DSLSchema):
    """ List all trivial fields of the CompanyDataConnection type """
    return (
    )
def list_trivial_fields_CompanyDataEdge(ds: DSLSchema):
    """ List all trivial fields of the CompanyDataEdge type """
    return (
    )
def list_trivial_fields_CompanyData(ds: DSLSchema):
    """ List all trivial fields of the CompanyData type """
    return (
        ds.CompanyData.company,
    )
def list_trivial_user_fields_CompanyData(ds: DSLSchema):
    """ List trivial fields of the CompanyData type accessible to USER role """
    return (
        ds.CompanyData.company,
    )
def list_trivial_fields_AdDomainDataConnection(ds: DSLSchema):
    """ List all trivial fields of the AdDomainDataConnection type """
    return (
    )
def list_trivial_fields_AdDomainDataEdge(ds: DSLSchema):
    """ List all trivial fields of the AdDomainDataEdge type """
    return (
    )
def list_trivial_fields_AdDomainData(ds: DSLSchema):
    """ List all trivial fields of the AdDomainData type """
    return (
        ds.AdDomainData.adDomain,
    )
def list_trivial_user_fields_AdDomainData(ds: DSLSchema):
    """ List trivial fields of the AdDomainData type accessible to USER role """
    return (
        ds.AdDomainData.adDomain,
    )
def list_trivial_fields_OrganizationalUnitDataConnection(ds: DSLSchema):
    """ List all trivial fields of the OrganizationalUnitDataConnection type """
    return (
    )
def list_trivial_fields_OrganizationalUnitDataEdge(ds: DSLSchema):
    """ List all trivial fields of the OrganizationalUnitDataEdge type """
    return (
    )
def list_trivial_fields_OrganizationalUnitData(ds: DSLSchema):
    """ List all trivial fields of the OrganizationalUnitData type """
    return (
        ds.OrganizationalUnitData.organizationalUnit,
    )
def list_trivial_user_fields_OrganizationalUnitData(ds: DSLSchema):
    """ List trivial fields of the OrganizationalUnitData type accessible to USER role """
    return (
        ds.OrganizationalUnitData.organizationalUnit,
    )

# End of file: andromeda/nonpublic/graph/tenant_service.proto

# File: andromeda/nonpublic/graph/agent_connector.proto
def list_trivial_fields_AgentConnectorsConnection(ds: DSLSchema):
    """ List all trivial fields of the AgentConnectorsConnection type """
    return (
    )
def list_trivial_fields_AgentConnectorEdge(ds: DSLSchema):
    """ List all trivial fields of the AgentConnectorEdge type """
    return (
    )
def list_trivial_fields_AgentConnector(ds: DSLSchema):
    """ List all trivial fields of the AgentConnector type """
    return (
        ds.AgentConnector.id,
        ds.AgentConnector.name,
        ds.AgentConnector.connectorId,
        ds.AgentConnector.authType,
        ds.AgentConnector.credentialMode,
        ds.AgentConnector.connectionInstanceId,
        ds.AgentConnector.status,
        ds.AgentConnector.endpoint,
        ds.AgentConnector.ownerType,
        ds.AgentConnector.ownerId,
        ds.AgentConnector.isShared,
        ds.AgentConnector.numAgentsUsing,
        ds.AgentConnector.transport,
    )

# End of file: andromeda/nonpublic/graph/agent_connector.proto

# File: andromeda/nonpublic/graph/agent_application.proto
def list_trivial_fields_AgentApplication(ds: DSLSchema):
    """ List all trivial fields of the AgentApplication type """
    return (
        ds.AgentApplication.id,
        ds.AgentApplication.numConnectors,
        ds.AgentApplication.numAgentInstances,
        ds.AgentApplication.numRoles,
        ds.AgentApplication.worstAuthType,
        ds.AgentApplication.worstCredentialMode,
        ds.AgentApplication.worstStatus,
        ds.AgentApplication.anySharedCredential,
        ds.AgentApplication.blastRisk,
        ds.AgentApplication.riskLevel,
        ds.AgentApplication.toolType,
        ds.AgentApplication.provenance,
    )
def list_trivial_user_fields_AgentApplication(ds: DSLSchema):
    """ List trivial fields of the AgentApplication type accessible to USER role """
    return (
        ds.AgentApplication.id,
        ds.AgentApplication.numConnectors,
        ds.AgentApplication.numAgentInstances,
        ds.AgentApplication.numRoles,
        ds.AgentApplication.worstAuthType,
        ds.AgentApplication.worstCredentialMode,
        ds.AgentApplication.worstStatus,
        ds.AgentApplication.anySharedCredential,
        ds.AgentApplication.blastRisk,
        ds.AgentApplication.riskLevel,
        ds.AgentApplication.toolType,
        ds.AgentApplication.provenance,
    )
def list_trivial_fields_AgentApplicationConnection(ds: DSLSchema):
    """ List all trivial fields of the AgentApplicationConnection type """
    return (
    )
def list_trivial_fields_AgentApplicationEdge(ds: DSLSchema):
    """ List all trivial fields of the AgentApplicationEdge type """
    return (
    )
def list_trivial_fields_AgentApplicationRole(ds: DSLSchema):
    """ List all trivial fields of the AgentApplicationRole type """
    return (
        ds.AgentApplicationRole.roleId,
        ds.AgentApplicationRole.roleName,
        ds.AgentApplicationRole.roleType,
        ds.AgentApplicationRole.viaConnectorIds,
        ds.AgentApplicationRole.blastRisk,
        ds.AgentApplicationRole.riskLevel,
    )
def list_trivial_user_fields_AgentApplicationRole(ds: DSLSchema):
    """ List trivial fields of the AgentApplicationRole type accessible to USER role """
    return (
        ds.AgentApplicationRole.roleId,
        ds.AgentApplicationRole.roleName,
        ds.AgentApplicationRole.roleType,
        ds.AgentApplicationRole.viaConnectorIds,
        ds.AgentApplicationRole.blastRisk,
        ds.AgentApplicationRole.riskLevel,
    )
def list_trivial_fields_AgentApplicationsSummary(ds: DSLSchema):
    """ List all trivial fields of the AgentApplicationsSummary type """
    return (
    )

# End of file: andromeda/nonpublic/graph/agent_application.proto

# File: andromeda/nonpublic/graph/user_behavior_service.proto
def list_trivial_fields_UserBehaviorEventsConnection(ds: DSLSchema):
    """ List all trivial fields of the UserBehaviorEventsConnection type """
    return (
    )
def list_trivial_fields_ExternalRiskEpisodesResult(ds: DSLSchema):
    """ List all trivial fields of the ExternalRiskEpisodesResult type """
    return (
    )
def list_trivial_fields_ExternalRiskEpisode(ds: DSLSchema):
    """ List all trivial fields of the ExternalRiskEpisode type """
    return (
        ds.ExternalRiskEpisode.openedAt,
        ds.ExternalRiskEpisode.closedAt,
        ds.ExternalRiskEpisode.status,
    )
def list_trivial_user_fields_ExternalRiskEpisode(ds: DSLSchema):
    """ List trivial fields of the ExternalRiskEpisode type accessible to USER role """
    return (
        ds.ExternalRiskEpisode.openedAt,
        ds.ExternalRiskEpisode.closedAt,
        ds.ExternalRiskEpisode.status,
    )
def list_trivial_fields_ExternalRiskEpisodeSource(ds: DSLSchema):
    """ List all trivial fields of the ExternalRiskEpisodeSource type """
    return (
        ds.ExternalRiskEpisodeSource.source,
        ds.ExternalRiskEpisodeSource.causeCount,
    )
def list_trivial_user_fields_ExternalRiskEpisodeSource(ds: DSLSchema):
    """ List trivial fields of the ExternalRiskEpisodeSource type accessible to USER role """
    return (
        ds.ExternalRiskEpisodeSource.source,
        ds.ExternalRiskEpisodeSource.causeCount,
    )
def list_trivial_fields_UserBehaviorEventsEdge(ds: DSLSchema):
    """ List all trivial fields of the UserBehaviorEventsEdge type """
    return (
    )
def list_trivial_fields_UserBehaviorEventsNode(ds: DSLSchema):
    """ List all trivial fields of the UserBehaviorEventsNode type """
    return (
        ds.UserBehaviorEventsNode.id,
        ds.UserBehaviorEventsNode.type,
        ds.UserBehaviorEventsNode.subtype,
        ds.UserBehaviorEventsNode.severity,
        ds.UserBehaviorEventsNode.eventTime,
        ds.UserBehaviorEventsNode.data,
        ds.UserBehaviorEventsNode.summary,
    )
def list_trivial_user_fields_UserBehaviorEventsNode(ds: DSLSchema):
    """ List trivial fields of the UserBehaviorEventsNode type accessible to USER role """
    return (
        ds.UserBehaviorEventsNode.id,
        ds.UserBehaviorEventsNode.severity,
        ds.UserBehaviorEventsNode.eventTime,
        ds.UserBehaviorEventsNode.data,
        ds.UserBehaviorEventsNode.summary,
    )
def list_trivial_fields_UserBehaviorEventsOrigin(ds: DSLSchema):
    """ List all trivial fields of the UserBehaviorEventsOrigin type """
    return (
        ds.UserBehaviorEventsOrigin.providerId,
        ds.UserBehaviorEventsOrigin.providerName,
        ds.UserBehaviorEventsOrigin.providerType,
        ds.UserBehaviorEventsOrigin.accountId,
        ds.UserBehaviorEventsOrigin.accountName,
        ds.UserBehaviorEventsOrigin.accountMode,
        ds.UserBehaviorEventsOrigin.identityId,
        ds.UserBehaviorEventsOrigin.policyId,
        ds.UserBehaviorEventsOrigin.location,
        ds.UserBehaviorEventsOrigin.device,
        ds.UserBehaviorEventsOrigin.userId,
    )

# End of file: andromeda/nonpublic/graph/user_behavior_service.proto

# File: andromeda/nonpublic/graph/agent_identity.proto
def list_trivial_fields_AgentIdentitiesConnection(ds: DSLSchema):
    """ List all trivial fields of the AgentIdentitiesConnection type """
    return (
    )
def list_trivial_fields_AgentIdentityEdge(ds: DSLSchema):
    """ List all trivial fields of the AgentIdentityEdge type """
    return (
    )
def list_trivial_fields_AgentIdentity(ds: DSLSchema):
    """ List all trivial fields of the AgentIdentity type """
    return (
        ds.AgentIdentity.id,
        ds.AgentIdentity.name,
        ds.AgentIdentity.state,
        ds.AgentIdentity.type,
        ds.AgentIdentity.createdAt,
        ds.AgentIdentity.blastRisk,
        ds.AgentIdentity.blastRiskLevel,
        ds.AgentIdentity.risk,
        ds.AgentIdentity.riskLevel,
        ds.AgentIdentity.activityCount,
        ds.AgentIdentity.lastActivityAt,
    )
def list_trivial_fields_AgentIdentitySignificanceData(ds: DSLSchema):
    """ List all trivial fields of the AgentIdentitySignificanceData type """
    return (
        ds.AgentIdentitySignificanceData.hasAdminPrivileges,
        ds.AgentIdentitySignificanceData.isInactive,
        ds.AgentIdentitySignificanceData.isOverprivileged,
        ds.AgentIdentitySignificanceData.isSharedAcrossAgents,
        ds.AgentIdentitySignificanceData.hasPrivilegeLeak,
    )
def list_trivial_fields_AgentIdentitiesSummary(ds: DSLSchema):
    """ List all trivial fields of the AgentIdentitiesSummary type """
    return (
    )
def list_trivial_fields_AgentIdentitiesGroupedByRiskLevel(ds: DSLSchema):
    """ List all trivial fields of the AgentIdentitiesGroupedByRiskLevel type """
    return (
        ds.AgentIdentitiesGroupedByRiskLevel.riskLevel,
        ds.AgentIdentitiesGroupedByRiskLevel.count,
    )
def list_trivial_fields_AgentIdentitiesGroupedByType(ds: DSLSchema):
    """ List all trivial fields of the AgentIdentitiesGroupedByType type """
    return (
        ds.AgentIdentitiesGroupedByType.type,
        ds.AgentIdentitiesGroupedByType.count,
    )
def list_trivial_fields_AgentIdentitiesGroupedByState(ds: DSLSchema):
    """ List all trivial fields of the AgentIdentitiesGroupedByState type """
    return (
        ds.AgentIdentitiesGroupedByState.state,
        ds.AgentIdentitiesGroupedByState.count,
    )

# End of file: andromeda/nonpublic/graph/agent_identity.proto

# File: andromeda/nonpublic/graph/itsm_profile_service.proto
def list_trivial_fields_ItsmProfilesConnection(ds: DSLSchema):
    """ List all trivial fields of the ItsmProfilesConnection type """
    return (
    )
def list_trivial_fields_ItsmProfileEdge(ds: DSLSchema):
    """ List all trivial fields of the ItsmProfileEdge type """
    return (
    )
def list_trivial_fields_ItsmProfileNode(ds: DSLSchema):
    """ List all trivial fields of the ItsmProfileNode type """
    return (
        ds.ItsmProfileNode.id,
        ds.ItsmProfileNode.name,
        ds.ItsmProfileNode.updatedAt,
        ds.ItsmProfileNode.integrationId,
    )

# End of file: andromeda/nonpublic/graph/itsm_profile_service.proto

# File: andromeda/nonpublic/graph/andromeda_agent_access_policy.proto
def list_trivial_fields_McpToolAction(ds: DSLSchema):
    """ List all trivial fields of the McpToolAction type """
    return (
        ds.McpToolAction.name,
        ds.McpToolAction.effect,
    )
def list_trivial_user_fields_McpToolAction(ds: DSLSchema):
    """ List trivial fields of the McpToolAction type accessible to USER role """
    return (
        ds.McpToolAction.name,
        ds.McpToolAction.effect,
    )
def list_trivial_fields_McpPolicyCondition(ds: DSLSchema):
    """ List all trivial fields of the McpPolicyCondition type """
    return (
        ds.McpPolicyCondition.attribute,
        ds.McpPolicyCondition.operator,
        ds.McpPolicyCondition.values,
        ds.McpPolicyCondition.expectedSource,
    )
def list_trivial_fields_McpToolGuardrail(ds: DSLSchema):
    """ List all trivial fields of the McpToolGuardrail type """
    return (
        ds.McpToolGuardrail.tool,
        ds.McpToolGuardrail.paramPath,
        ds.McpToolGuardrail.operator,
        ds.McpToolGuardrail.values,
        ds.McpToolGuardrail.outcome,
        ds.McpToolGuardrail.message,
    )
def list_trivial_fields_AgentAppAccessPolicy(ds: DSLSchema):
    """ List all trivial fields of the AgentAppAccessPolicy type """
    return (
        ds.AgentAppAccessPolicy.id,
        ds.AgentAppAccessPolicy.name,
        ds.AgentAppAccessPolicy.applicationId,
        ds.AgentAppAccessPolicy.applicationName,
        ds.AgentAppAccessPolicy.createdAt,
        ds.AgentAppAccessPolicy.updatedAt,
        ds.AgentAppAccessPolicy.blastRisk,
        ds.AgentAppAccessPolicy.blastRiskLevel,
    )
def list_trivial_user_fields_AgentAppAccessPolicy(ds: DSLSchema):
    """ List trivial fields of the AgentAppAccessPolicy type accessible to USER role """
    return (
        ds.AgentAppAccessPolicy.id,
        ds.AgentAppAccessPolicy.name,
        ds.AgentAppAccessPolicy.applicationId,
        ds.AgentAppAccessPolicy.applicationName,
        ds.AgentAppAccessPolicy.createdAt,
        ds.AgentAppAccessPolicy.updatedAt,
        ds.AgentAppAccessPolicy.blastRisk,
        ds.AgentAppAccessPolicy.blastRiskLevel,
    )
def list_trivial_fields_AgentAppAccessPolicyEdge(ds: DSLSchema):
    """ List all trivial fields of the AgentAppAccessPolicyEdge type """
    return (
    )
def list_trivial_fields_AgentAppAccessPolicyConnection(ds: DSLSchema):
    """ List all trivial fields of the AgentAppAccessPolicyConnection type """
    return (
    )
def list_trivial_fields_AgentAppAccessPoliciesSummary(ds: DSLSchema):
    """ List all trivial fields of the AgentAppAccessPoliciesSummary type """
    return (
    )
def list_trivial_fields_AgentPolicyAttribute(ds: DSLSchema):
    """ List all trivial fields of the AgentPolicyAttribute type """
    return (
        ds.AgentPolicyAttribute.key,
        ds.AgentPolicyAttribute.label,
        ds.AgentPolicyAttribute.category,
        ds.AgentPolicyAttribute.type,
        ds.AgentPolicyAttribute.enumValues,
        ds.AgentPolicyAttribute.operators,
        ds.AgentPolicyAttribute.description,
    )
def list_trivial_user_fields_AgentPolicyAttribute(ds: DSLSchema):
    """ List trivial fields of the AgentPolicyAttribute type accessible to USER role """
    return (
        ds.AgentPolicyAttribute.key,
        ds.AgentPolicyAttribute.label,
        ds.AgentPolicyAttribute.category,
        ds.AgentPolicyAttribute.type,
        ds.AgentPolicyAttribute.enumValues,
        ds.AgentPolicyAttribute.operators,
        ds.AgentPolicyAttribute.description,
    )
def list_trivial_fields_AgentPolicyAttributeCatalog(ds: DSLSchema):
    """ List all trivial fields of the AgentPolicyAttributeCatalog type """
    return (
    )
def list_trivial_fields_AgentPolicyAttributeValues(ds: DSLSchema):
    """ List all trivial fields of the AgentPolicyAttributeValues type """
    return (
        ds.AgentPolicyAttributeValues.values,
    )
def list_trivial_user_fields_AgentPolicyAttributeValues(ds: DSLSchema):
    """ List trivial fields of the AgentPolicyAttributeValues type accessible to USER role """
    return (
        ds.AgentPolicyAttributeValues.values,
    )

# End of file: andromeda/nonpublic/graph/andromeda_agent_access_policy.proto

# File: andromeda/nonpublic/graph/user_data_mapping_service.proto
def list_trivial_fields_UserDataMappingCapabilities(ds: DSLSchema):
    """ List all trivial fields of the UserDataMappingCapabilities type """
    return (
    )
def list_trivial_fields_SourceMatchTypeCapability(ds: DSLSchema):
    """ List all trivial fields of the SourceMatchTypeCapability type """
    return (
        ds.SourceMatchTypeCapability.matchType,
        ds.SourceMatchTypeCapability.supportedOps,
    )
def list_trivial_fields_SourceRuleCapability(ds: DSLSchema):
    """ List all trivial fields of the SourceRuleCapability type """
    return (
        ds.SourceRuleCapability.actionType,
    )
def list_trivial_fields_DataRuleCapability(ds: DSLSchema):
    """ List all trivial fields of the DataRuleCapability type """
    return (
        ds.DataRuleCapability.actionType,
        ds.DataRuleCapability.supportedMatchTypes,
    )

# End of file: andromeda/nonpublic/graph/user_data_mapping_service.proto

# File: andromeda/nonpublic/graph/ispm_dashboard_widget_config_service.proto
def list_trivial_fields_IspmDashboardWidgetConfigConnection(ds: DSLSchema):
    """ List all trivial fields of the IspmDashboardWidgetConfigConnection type """
    return (
    )
def list_trivial_fields_IspmDashboardWidgetConfigEdge(ds: DSLSchema):
    """ List all trivial fields of the IspmDashboardWidgetConfigEdge type """
    return (
    )
def list_trivial_fields_IspmDashboardWidgetConfigNode(ds: DSLSchema):
    """ List all trivial fields of the IspmDashboardWidgetConfigNode type """
    return (
        ds.IspmDashboardWidgetConfigNode.id,
        ds.IspmDashboardWidgetConfigNode.explorerViewId,
        ds.IspmDashboardWidgetConfigNode.widgetType,
    )

# End of file: andromeda/nonpublic/graph/ispm_dashboard_widget_config_service.proto

# File: andromeda/nonpublic/graph/service_identity.proto
def list_trivial_fields_UnifiedServiceIdentityPoliciesDataConnection(ds: DSLSchema):
    """ List all trivial fields of the UnifiedServiceIdentityPoliciesDataConnection type """
    return (
    )
def list_trivial_fields_UnifiedServiceIdentityPolicyDataEdge(ds: DSLSchema):
    """ List all trivial fields of the UnifiedServiceIdentityPolicyDataEdge type """
    return (
    )
def list_trivial_fields_UnifiedServiceIdentityPolicyData(ds: DSLSchema):
    """ List all trivial fields of the UnifiedServiceIdentityPolicyData type """
    return (
        ds.UnifiedServiceIdentityPolicyData.policyId,
        ds.UnifiedServiceIdentityPolicyData.policyName,
        ds.UnifiedServiceIdentityPolicyData.blastRisk,
        ds.UnifiedServiceIdentityPolicyData.blastRiskLevel,
        ds.UnifiedServiceIdentityPolicyData.isBlastRiskComputed,
        ds.UnifiedServiceIdentityPolicyData.hasAdminPermissions,
        ds.UnifiedServiceIdentityPolicyData.policyType,
        ds.UnifiedServiceIdentityPolicyData.excessivePrivilegeScore,
        ds.UnifiedServiceIdentityPolicyData.highRiskFrequentlyUsedPermissionsCount,
        ds.UnifiedServiceIdentityPolicyData.highRiskInfrequentlyUsedPermissionsCount,
        ds.UnifiedServiceIdentityPolicyData.highRiskUnusedPermissionsCount,
        ds.UnifiedServiceIdentityPolicyData.lowRiskFrequentlyUsedPermissionsCount,
        ds.UnifiedServiceIdentityPolicyData.lowRiskInfrequentlyUsedPermissionsCount,
        ds.UnifiedServiceIdentityPolicyData.lowRiskUnusedPermissionsCount,
        ds.UnifiedServiceIdentityPolicyData.untrackedPermissionsCount,
        ds.UnifiedServiceIdentityPolicyData.unusedPermissionsPercentage,
        ds.UnifiedServiceIdentityPolicyData.accountId,
        ds.UnifiedServiceIdentityPolicyData.accountName,
        ds.UnifiedServiceIdentityPolicyData.accountMode,
        ds.UnifiedServiceIdentityPolicyData.roleTrustDocument,
    )
def list_trivial_fields_ServiceIdentityProviderDataEdge(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentityProviderDataEdge type """
    return (
    )
def list_trivial_fields_ServiceIdentityProvidersDataConnection(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentityProvidersDataConnection type """
    return (
    )
def list_trivial_fields_ServiceIdentityProviderData(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentityProviderData type """
    return (
        ds.ServiceIdentityProviderData.providerId,
        ds.ServiceIdentityProviderData.providerName,
        ds.ServiceIdentityProviderData.type,
        ds.ServiceIdentityProviderData.blastRisk,
        ds.ServiceIdentityProviderData.isBlastRiskComputed,
        ds.ServiceIdentityProviderData.providerCategory,
        ds.ServiceIdentityProviderData.providerTierId,
        ds.ServiceIdentityProviderData.providerTierName,
        ds.ServiceIdentityProviderData.providerBindingType,
        ds.ServiceIdentityProviderData.providerType,
        ds.ServiceIdentityProviderData.accountsCount,
        ds.ServiceIdentityProviderData.authType,
        ds.ServiceIdentityProviderData.activityCount,
        ds.ServiceIdentityProviderData.lastActivityAt,
        ds.ServiceIdentityProviderData.userResolvedAssignmentsCount,
    )
def list_trivial_user_fields_ServiceIdentityProviderData(ds: DSLSchema):
    """ List trivial fields of the ServiceIdentityProviderData type accessible to USER role """
    return (
        ds.ServiceIdentityProviderData.userResolvedAssignmentsCount,
    )
def list_trivial_fields_ServiceIdentityResolvedAssignmentsData(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentityResolvedAssignmentsData type """
    return (
    )
def list_trivial_fields_ServiceIdentityProviderAssignmentData(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentityProviderAssignmentData type """
    return (
        ds.ServiceIdentityProviderAssignmentData.assignmentType,
        ds.ServiceIdentityProviderAssignmentData.accessRequestId,
        ds.ServiceIdentityProviderAssignmentData.isAndromedaManaged,
        ds.ServiceIdentityProviderAssignmentData.status,
        ds.ServiceIdentityProviderAssignmentData.isDirectBinding,
    )
def list_trivial_fields_ServiceIdentityResolvedAssignmentsEdge(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentityResolvedAssignmentsEdge type """
    return (
    )
def list_trivial_fields_ServiceIdentityResolvedAssignmentsConnection(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentityResolvedAssignmentsConnection type """
    return (
    )
def list_trivial_fields_ServiceIdentityOpsInsightData(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentityOpsInsightData type """
    return (
        ds.ServiceIdentityOpsInsightData.type,
        ds.ServiceIdentityOpsInsightData.category,
        ds.ServiceIdentityOpsInsightData.isAccepted,
    )
def list_trivial_user_fields_ServiceIdentityOpsInsightData(ds: DSLSchema):
    """ List trivial fields of the ServiceIdentityOpsInsightData type accessible to USER role """
    return (
        ds.ServiceIdentityOpsInsightData.type,
        ds.ServiceIdentityOpsInsightData.category,
    )
def list_trivial_fields_ServiceIdentitySignificanceData(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentitySignificanceData type """
    return (
        ds.ServiceIdentitySignificanceData.isRiskAccepted,
        ds.ServiceIdentitySignificanceData.hasAdminPrivileges,
        ds.ServiceIdentitySignificanceData.hasCrossAccountWithCriticalityEscalation,
        ds.ServiceIdentitySignificanceData.isInactive,
        ds.ServiceIdentitySignificanceData.isEksClusterNotFound,
        ds.ServiceIdentitySignificanceData.isOidcProviderNotFound,
        ds.ServiceIdentitySignificanceData.hasMultipleBindingsForEks,
        ds.ServiceIdentitySignificanceData.isSamlProviderNotFound,
        ds.ServiceIdentitySignificanceData.isEksServiceAccountWithoutConstraint,
        ds.ServiceIdentitySignificanceData.isEksServiceAccountWithInvalidTrust,
        ds.ServiceIdentitySignificanceData.multipleNhisShareSameAwsRole,
        ds.ServiceIdentitySignificanceData.isFederatedSubjectUnconstrained,
        ds.ServiceIdentitySignificanceData.isFederatedSubjectWildcard,
        ds.ServiceIdentitySignificanceData.isFederatedSubjectNegatedTrust,
        ds.ServiceIdentitySignificanceData.hasNoPolicyBindings,
        ds.ServiceIdentitySignificanceData.hasOverPrivilegedRole,
        ds.ServiceIdentitySignificanceData.hasUnusedRole,
    )
def list_trivial_fields_ServiceIdentityAccountsDataConnection(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentityAccountsDataConnection type """
    return (
    )
def list_trivial_fields_ServiceIdentityAccountDataEdge(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentityAccountDataEdge type """
    return (
    )
def list_trivial_fields_ServiceIdentityAccountData(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentityAccountData type """
    return (
        ds.ServiceIdentityAccountData.accountId,
        ds.ServiceIdentityAccountData.accountName,
        ds.ServiceIdentityAccountData.sensitive,
        ds.ServiceIdentityAccountData.criticality,
        ds.ServiceIdentityAccountData.environment,
        ds.ServiceIdentityAccountData.blastRisk,
        ds.ServiceIdentityAccountData.blastRiskLevel,
        ds.ServiceIdentityAccountData.isBlastRiskComputed,
        ds.ServiceIdentityAccountData.highRiskFrequentlyUsedPermissionsCount,
        ds.ServiceIdentityAccountData.highRiskInfrequentlyUsedPermissionsCount,
        ds.ServiceIdentityAccountData.highRiskUnusedPermissionsCount,
        ds.ServiceIdentityAccountData.lowRiskFrequentlyUsedPermissionsCount,
        ds.ServiceIdentityAccountData.lowRiskInfrequentlyUsedPermissionsCount,
        ds.ServiceIdentityAccountData.lowRiskUnusedPermissionsCount,
        ds.ServiceIdentityAccountData.untrackedPermissionsCount,
        ds.ServiceIdentityAccountData.unusedPermissionsPercentage,
        ds.ServiceIdentityAccountData.totalPermissions,
        ds.ServiceIdentityAccountData.excessivePrivilegeScore,
        ds.ServiceIdentityAccountData.isRiskAccepted,
        ds.ServiceIdentityAccountData.servicesUsed,
        ds.ServiceIdentityAccountData.computedBlastRisk,
        ds.ServiceIdentityAccountData.computedBlastRiskLevel,
        ds.ServiceIdentityAccountData.activityCount,
        ds.ServiceIdentityAccountData.lastActivityAt,
        ds.ServiceIdentityAccountData.mode,
    )
def list_trivial_fields_ServiceIdentityPoliciesDataConnection(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentityPoliciesDataConnection type """
    return (
    )
def list_trivial_fields_ServiceIdentityPolicyDataEdge(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentityPolicyDataEdge type """
    return (
    )
def list_trivial_fields_ServiceIdentityPolicyData(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentityPolicyData type """
    return (
        ds.ServiceIdentityPolicyData.policyId,
        ds.ServiceIdentityPolicyData.policyName,
        ds.ServiceIdentityPolicyData.blastRisk,
        ds.ServiceIdentityPolicyData.blastRiskLevel,
        ds.ServiceIdentityPolicyData.isBlastRiskComputed,
        ds.ServiceIdentityPolicyData.hasAdminPermissions,
        ds.ServiceIdentityPolicyData.policyType,
        ds.ServiceIdentityPolicyData.excessivePrivilegeScore,
        ds.ServiceIdentityPolicyData.highRiskFrequentlyUsedPermissionsCount,
        ds.ServiceIdentityPolicyData.highRiskInfrequentlyUsedPermissionsCount,
        ds.ServiceIdentityPolicyData.highRiskUnusedPermissionsCount,
        ds.ServiceIdentityPolicyData.lowRiskFrequentlyUsedPermissionsCount,
        ds.ServiceIdentityPolicyData.lowRiskInfrequentlyUsedPermissionsCount,
        ds.ServiceIdentityPolicyData.lowRiskUnusedPermissionsCount,
        ds.ServiceIdentityPolicyData.untrackedPermissionsCount,
        ds.ServiceIdentityPolicyData.unusedPermissionsPercentage,
        ds.ServiceIdentityPolicyData.roleTrustDocument,
    )
def list_trivial_fields_ServiceIdentitiesConnection(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentitiesConnection type """
    return (
        ds.ServiceIdentitiesConnection.serviceIdentityIds,
    )
def list_trivial_fields_TrustedService(ds: DSLSchema):
    """ List all trivial fields of the TrustedService type """
    return (
        ds.TrustedService.name,
    )
def list_trivial_fields_EksClusterDetails(ds: DSLSchema):
    """ List all trivial fields of the EksClusterDetails type """
    return (
        ds.EksClusterDetails.name,
    )
def list_trivial_fields_AwsExternalServiceIdentity(ds: DSLSchema):
    """ List all trivial fields of the AwsExternalServiceIdentity type """
    return (
        ds.AwsExternalServiceIdentity.subType,
    )
def list_trivial_fields_AzureServiceIdentity(ds: DSLSchema):
    """ List all trivial fields of the AzureServiceIdentity type """
    return (
        ds.AzureServiceIdentity.subType,
    )
def list_trivial_fields_GcpServiceIdentity(ds: DSLSchema):
    """ List all trivial fields of the GcpServiceIdentity type """
    return (
        ds.GcpServiceIdentity.subType,
    )
def list_trivial_fields_KubernetesServiceIdentity(ds: DSLSchema):
    """ List all trivial fields of the KubernetesServiceIdentity type """
    return (
        ds.KubernetesServiceIdentity.subType,
    )
def list_trivial_fields_SalesforceServiceIdentity(ds: DSLSchema):
    """ List all trivial fields of the SalesforceServiceIdentity type """
    return (
        ds.SalesforceServiceIdentity.subType,
    )
def list_trivial_fields_AgentServiceIdentity(ds: DSLSchema):
    """ List all trivial fields of the AgentServiceIdentity type """
    return (
        ds.AgentServiceIdentity.subType,
    )
def list_trivial_fields_ServiceIdentity(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentity type """
    return (
        ds.ServiceIdentity.id,
        ds.ServiceIdentity.username,
        ds.ServiceIdentity.state,
        ds.ServiceIdentity.identityState,
        ds.ServiceIdentity.serviceIdentityType,
        ds.ServiceIdentity.isAndromedaManaged,
        ds.ServiceIdentity.createdAt,
        ds.ServiceIdentity.awsExternalServiceIdentitySubType,
        ds.ServiceIdentity.blastRisk,
        ds.ServiceIdentity.blastRiskLevel,
        ds.ServiceIdentity.isBlastRiskComputed,
        ds.ServiceIdentity.risk,
        ds.ServiceIdentity.riskLevel,
        ds.ServiceIdentity.trustedService,
        ds.ServiceIdentity.eksClusterName,
        ds.ServiceIdentity.originAccountId,
        ds.ServiceIdentity.originAccountName,
        ds.ServiceIdentity.roleTrustConditionType,
        ds.ServiceIdentity.activityCount,
        ds.ServiceIdentity.numFailedActions,
        ds.ServiceIdentity.lastActivityAt,
        ds.ServiceIdentity.updatedAt,
    )
def list_trivial_user_fields_ServiceIdentity(ds: DSLSchema):
    """ List trivial fields of the ServiceIdentity type accessible to USER role """
    return (
        ds.ServiceIdentity.id,
        ds.ServiceIdentity.username,
        ds.ServiceIdentity.identityState,
        ds.ServiceIdentity.serviceIdentityType,
        ds.ServiceIdentity.isAndromedaManaged,
    )
def list_trivial_fields_ServiceIdentityEdge(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentityEdge type """
    return (
    )
def list_trivial_fields_OriginData(ds: DSLSchema):
    """ List all trivial fields of the OriginData type """
    return (
        ds.OriginData.providerId,
        ds.OriginData.providerName,
        ds.OriginData.folderId,
        ds.OriginData.folderName,
        ds.OriginData.accountId,
        ds.OriginData.accountName,
        ds.OriginData.resourceGroupId,
        ds.OriginData.resourceGroupName,
        ds.OriginData.defaultOriginId,
        ds.OriginData.defaultOriginName,
    )
def list_trivial_fields_ServiceIdentityRiskFactorData(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentityRiskFactorData type """
    return (
        ds.ServiceIdentityRiskFactorData.type,
        ds.ServiceIdentityRiskFactorData.category,
    )
def list_trivial_user_fields_ServiceIdentityRiskFactorData(ds: DSLSchema):
    """ List trivial fields of the ServiceIdentityRiskFactorData type accessible to USER role """
    return (
        ds.ServiceIdentityRiskFactorData.type,
    )
def list_trivial_fields_ServiceIdentityRiskFactors(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentityRiskFactors type """
    return (
        ds.ServiceIdentityRiskFactors.noHumanOwner,
        ds.ServiceIdentityRiskFactors.consoleAccess,
        ds.ServiceIdentityRiskFactors.sharedAcrossApps,
        ds.ServiceIdentityRiskFactors.accessedFromOutside,
        ds.ServiceIdentityRiskFactors.anamalousCloudActivities,
        ds.ServiceIdentityRiskFactors.highBlastRisk,
        ds.ServiceIdentityRiskFactors.passwordHygiene,
        ds.ServiceIdentityRiskFactors.keyHygiene,
        ds.ServiceIdentityRiskFactors.staleOwner,
        ds.ServiceIdentityRiskFactors.accessKeyRotationPastDueDate,
    )
def list_trivial_fields_ServiceIdentitiesSummary(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentitiesSummary type """
    return (
    )
def list_trivial_fields_ServiceIdentitiesWithInsightsSummary(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentitiesWithInsightsSummary type """
    return (
        ds.ServiceIdentitiesWithInsightsSummary.count,
    )
def list_trivial_fields_ServiceIdentitiesGroupedByType(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentitiesGroupedByType type """
    return (
        ds.ServiceIdentitiesGroupedByType.serviceIdentityType,
        ds.ServiceIdentitiesGroupedByType.count,
        ds.ServiceIdentitiesGroupedByType.providerType,
    )
def list_trivial_fields_ServiceIdentitiesGroupedByAwsExternalSubType(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentitiesGroupedByAwsExternalSubType type """
    return (
        ds.ServiceIdentitiesGroupedByAwsExternalSubType.awsExternalServiceIdentitySubType,
        ds.ServiceIdentitiesGroupedByAwsExternalSubType.count,
    )
def list_trivial_fields_ServiceIdentityGroupedBySignificance(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentityGroupedBySignificance type """
    return (
        ds.ServiceIdentityGroupedBySignificance.significance,
        ds.ServiceIdentityGroupedBySignificance.count,
        ds.ServiceIdentityGroupedBySignificance.acceptedCount,
    )
def list_trivial_fields_IdentityGroupedByTrustedService(ds: DSLSchema):
    """ List all trivial fields of the IdentityGroupedByTrustedService type """
    return (
        ds.IdentityGroupedByTrustedService.trustedService,
        ds.IdentityGroupedByTrustedService.count,
    )
def list_trivial_fields_ClientSetForServiceIdentity(ds: DSLSchema):
    """ List all trivial fields of the ClientSetForServiceIdentity type """
    return (
    )
def list_trivial_fields_ClientConnection(ds: DSLSchema):
    """ List all trivial fields of the ClientConnection type """
    return (
    )
def list_trivial_fields_ClientEdge(ds: DSLSchema):
    """ List all trivial fields of the ClientEdge type """
    return (
    )
def list_trivial_fields_ClientData(ds: DSLSchema):
    """ List all trivial fields of the ClientData type """
    return (
        ds.ClientData.id,
        ds.ClientData.name,
        ds.ClientData.clientType,
        ds.ClientData.externalId,
    )
def list_trivial_fields_ServiceInstancesConnection(ds: DSLSchema):
    """ List all trivial fields of the ServiceInstancesConnection type """
    return (
    )
def list_trivial_fields_ServiceInstanceEdge(ds: DSLSchema):
    """ List all trivial fields of the ServiceInstanceEdge type """
    return (
    )
def list_trivial_fields_ServiceInstance(ds: DSLSchema):
    """ List all trivial fields of the ServiceInstance type """
    return (
        ds.ServiceInstance.serviceType,
        ds.ServiceInstance.serviceInstanceName,
    )
def list_trivial_fields_IdentityGroupedByMetadata(ds: DSLSchema):
    """ List all trivial fields of the IdentityGroupedByMetadata type """
    return (
    )
def list_trivial_fields_ServiceIdentitiesGroupedByEksCluster(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentitiesGroupedByEksCluster type """
    return (
        ds.ServiceIdentitiesGroupedByEksCluster.eksClusterName,
        ds.ServiceIdentitiesGroupedByEksCluster.count,
    )
def list_trivial_fields_ServiceIdentitiesGroupedByAzureServiceIdentitySubType(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentitiesGroupedByAzureServiceIdentitySubType type """
    return (
        ds.ServiceIdentitiesGroupedByAzureServiceIdentitySubType.azureServiceIdentitySubType,
        ds.ServiceIdentitiesGroupedByAzureServiceIdentitySubType.count,
    )
def list_trivial_fields_ServiceIdentitiesGroupedByGcpServiceIdentitySubType(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentitiesGroupedByGcpServiceIdentitySubType type """
    return (
        ds.ServiceIdentitiesGroupedByGcpServiceIdentitySubType.gcpServiceIdentitySubType,
        ds.ServiceIdentitiesGroupedByGcpServiceIdentitySubType.count,
    )

# End of file: andromeda/nonpublic/graph/service_identity.proto

# File: andromeda/nonpublic/graph/as_gql_common.proto
def list_trivial_fields_ScopeInsightData(ds: DSLSchema):
    """ List all trivial fields of the ScopeInsightData type """
    return (
        ds.ScopeInsightData.hiWithHighBlastRisk,
        ds.ScopeInsightData.nhiWithHighBlastRisk,
        ds.ScopeInsightData.hiWithAdminPrivileges,
        ds.ScopeInsightData.nhiWithAdminPrivileges,
    )
def list_trivial_user_fields_ScopeInsightData(ds: DSLSchema):
    """ List trivial fields of the ScopeInsightData type accessible to USER role """
    return (
        ds.ScopeInsightData.hiWithHighBlastRisk,
        ds.ScopeInsightData.nhiWithHighBlastRisk,
        ds.ScopeInsightData.hiWithAdminPrivileges,
        ds.ScopeInsightData.nhiWithAdminPrivileges,
    )
def list_trivial_fields_ProviderScopeData(ds: DSLSchema):
    """ List all trivial fields of the ProviderScopeData type """
    return (
        ds.ProviderScopeData.name,
        ds.ProviderScopeData.id,
        ds.ProviderScopeData.externalId,
        ds.ProviderScopeData.type,
        ds.ProviderScopeData.isInherited,
        ds.ProviderScopeData.providerType,
        ds.ProviderScopeData.description,
    )
def list_trivial_user_fields_ProviderScopeData(ds: DSLSchema):
    """ List trivial fields of the ProviderScopeData type accessible to USER role """
    return (
        ds.ProviderScopeData.name,
        ds.ProviderScopeData.id,
        ds.ProviderScopeData.externalId,
        ds.ProviderScopeData.type,
        ds.ProviderScopeData.isInherited,
        ds.ProviderScopeData.providerType,
        ds.ProviderScopeData.description,
    )
def list_trivial_fields_FolderScopeData(ds: DSLSchema):
    """ List all trivial fields of the FolderScopeData type """
    return (
        ds.FolderScopeData.name,
        ds.FolderScopeData.id,
        ds.FolderScopeData.externalId,
        ds.FolderScopeData.isInherited,
        ds.FolderScopeData.type,
        ds.FolderScopeData.providerId,
        ds.FolderScopeData.description,
    )
def list_trivial_user_fields_FolderScopeData(ds: DSLSchema):
    """ List trivial fields of the FolderScopeData type accessible to USER role """
    return (
        ds.FolderScopeData.name,
        ds.FolderScopeData.id,
        ds.FolderScopeData.externalId,
        ds.FolderScopeData.isInherited,
        ds.FolderScopeData.type,
        ds.FolderScopeData.providerId,
        ds.FolderScopeData.description,
    )
def list_trivial_fields_PopulationScopeData(ds: DSLSchema):
    """ List all trivial fields of the PopulationScopeData type """
    return (
        ds.PopulationScopeData.name,
        ds.PopulationScopeData.id,
        ds.PopulationScopeData.externalId,
        ds.PopulationScopeData.type,
        ds.PopulationScopeData.isInherited,
        ds.PopulationScopeData.description,
        ds.PopulationScopeData.label,
        ds.PopulationScopeData.createdAt,
        ds.PopulationScopeData.lastUpdatedAt,
        ds.PopulationScopeData.providerId,
    )
def list_trivial_user_fields_PopulationScopeData(ds: DSLSchema):
    """ List trivial fields of the PopulationScopeData type accessible to USER role """
    return (
        ds.PopulationScopeData.name,
        ds.PopulationScopeData.id,
        ds.PopulationScopeData.externalId,
        ds.PopulationScopeData.type,
        ds.PopulationScopeData.isInherited,
        ds.PopulationScopeData.description,
        ds.PopulationScopeData.providerId,
    )
def list_trivial_fields_AccountScopeData(ds: DSLSchema):
    """ List all trivial fields of the AccountScopeData type """
    return (
        ds.AccountScopeData.name,
        ds.AccountScopeData.id,
        ds.AccountScopeData.externalId,
        ds.AccountScopeData.isInherited,
        ds.AccountScopeData.type,
        ds.AccountScopeData.providerId,
        ds.AccountScopeData.description,
    )
def list_trivial_user_fields_AccountScopeData(ds: DSLSchema):
    """ List trivial fields of the AccountScopeData type accessible to USER role """
    return (
        ds.AccountScopeData.name,
        ds.AccountScopeData.id,
        ds.AccountScopeData.externalId,
        ds.AccountScopeData.isInherited,
        ds.AccountScopeData.type,
        ds.AccountScopeData.providerId,
        ds.AccountScopeData.description,
    )
def list_trivial_fields_ResourceGroupScopeData(ds: DSLSchema):
    """ List all trivial fields of the ResourceGroupScopeData type """
    return (
        ds.ResourceGroupScopeData.name,
        ds.ResourceGroupScopeData.id,
        ds.ResourceGroupScopeData.externalId,
        ds.ResourceGroupScopeData.isInherited,
        ds.ResourceGroupScopeData.type,
        ds.ResourceGroupScopeData.providerId,
        ds.ResourceGroupScopeData.description,
    )
def list_trivial_user_fields_ResourceGroupScopeData(ds: DSLSchema):
    """ List trivial fields of the ResourceGroupScopeData type accessible to USER role """
    return (
        ds.ResourceGroupScopeData.name,
        ds.ResourceGroupScopeData.id,
        ds.ResourceGroupScopeData.externalId,
        ds.ResourceGroupScopeData.isInherited,
        ds.ResourceGroupScopeData.type,
        ds.ResourceGroupScopeData.providerId,
        ds.ResourceGroupScopeData.description,
    )
def list_trivial_fields_GroupScopeData(ds: DSLSchema):
    """ List all trivial fields of the GroupScopeData type """
    return (
        ds.GroupScopeData.name,
        ds.GroupScopeData.id,
        ds.GroupScopeData.externalId,
        ds.GroupScopeData.isInherited,
        ds.GroupScopeData.type,
        ds.GroupScopeData.providerId,
        ds.GroupScopeData.description,
    )
def list_trivial_user_fields_GroupScopeData(ds: DSLSchema):
    """ List trivial fields of the GroupScopeData type accessible to USER role """
    return (
        ds.GroupScopeData.name,
        ds.GroupScopeData.id,
        ds.GroupScopeData.externalId,
        ds.GroupScopeData.isInherited,
        ds.GroupScopeData.type,
        ds.GroupScopeData.providerId,
        ds.GroupScopeData.description,
    )
def list_trivial_fields_ResourceScopeData(ds: DSLSchema):
    """ List all trivial fields of the ResourceScopeData type """
    return (
        ds.ResourceScopeData.name,
        ds.ResourceScopeData.id,
        ds.ResourceScopeData.externalId,
        ds.ResourceScopeData.isInherited,
        ds.ResourceScopeData.resourceType,
        ds.ResourceScopeData.type,
        ds.ResourceScopeData.providerId,
        ds.ResourceScopeData.description,
    )
def list_trivial_user_fields_ResourceScopeData(ds: DSLSchema):
    """ List trivial fields of the ResourceScopeData type accessible to USER role """
    return (
        ds.ResourceScopeData.name,
        ds.ResourceScopeData.id,
        ds.ResourceScopeData.externalId,
        ds.ResourceScopeData.isInherited,
        ds.ResourceScopeData.resourceType,
        ds.ResourceScopeData.type,
        ds.ResourceScopeData.providerId,
        ds.ResourceScopeData.description,
    )
def list_trivial_fields_AgentConnectionScopeData(ds: DSLSchema):
    """ List all trivial fields of the AgentConnectionScopeData type """
    return (
        ds.AgentConnectionScopeData.name,
        ds.AgentConnectionScopeData.id,
        ds.AgentConnectionScopeData.externalId,
        ds.AgentConnectionScopeData.isInherited,
        ds.AgentConnectionScopeData.resourceType,
        ds.AgentConnectionScopeData.type,
        ds.AgentConnectionScopeData.providerId,
        ds.AgentConnectionScopeData.connectorId,
        ds.AgentConnectionScopeData.authType,
        ds.AgentConnectionScopeData.credentialMode,
        ds.AgentConnectionScopeData.connectionStatus,
        ds.AgentConnectionScopeData.isShared,
        ds.AgentConnectionScopeData.ownerType,
        ds.AgentConnectionScopeData.ownerId,
        ds.AgentConnectionScopeData.endpoint,
        ds.AgentConnectionScopeData.applicationId,
        ds.AgentConnectionScopeData.risk,
        ds.AgentConnectionScopeData.riskLevel,
        ds.AgentConnectionScopeData.governance,
        ds.AgentConnectionScopeData.description,
        ds.AgentConnectionScopeData.toolType,
        ds.AgentConnectionScopeData.connectorDisplayName,
    )
def list_trivial_user_fields_AgentConnectionScopeData(ds: DSLSchema):
    """ List trivial fields of the AgentConnectionScopeData type accessible to USER role """
    return (
        ds.AgentConnectionScopeData.name,
        ds.AgentConnectionScopeData.id,
        ds.AgentConnectionScopeData.externalId,
        ds.AgentConnectionScopeData.isInherited,
        ds.AgentConnectionScopeData.type,
        ds.AgentConnectionScopeData.providerId,
        ds.AgentConnectionScopeData.connectorId,
        ds.AgentConnectionScopeData.authType,
        ds.AgentConnectionScopeData.credentialMode,
        ds.AgentConnectionScopeData.connectionStatus,
        ds.AgentConnectionScopeData.isShared,
        ds.AgentConnectionScopeData.ownerType,
        ds.AgentConnectionScopeData.ownerId,
        ds.AgentConnectionScopeData.endpoint,
        ds.AgentConnectionScopeData.applicationId,
        ds.AgentConnectionScopeData.risk,
        ds.AgentConnectionScopeData.riskLevel,
        ds.AgentConnectionScopeData.governance,
        ds.AgentConnectionScopeData.description,
        ds.AgentConnectionScopeData.toolType,
        ds.AgentConnectionScopeData.connectorDisplayName,
    )
def list_trivial_fields_IdpApplicationScopeData(ds: DSLSchema):
    """ List all trivial fields of the IdpApplicationScopeData type """
    return (
        ds.IdpApplicationScopeData.name,
        ds.IdpApplicationScopeData.id,
        ds.IdpApplicationScopeData.externalId,
        ds.IdpApplicationScopeData.type,
        ds.IdpApplicationScopeData.isInherited,
        ds.IdpApplicationScopeData.providerId,
        ds.IdpApplicationScopeData.description,
    )
def list_trivial_user_fields_IdpApplicationScopeData(ds: DSLSchema):
    """ List trivial fields of the IdpApplicationScopeData type accessible to USER role """
    return (
        ds.IdpApplicationScopeData.name,
        ds.IdpApplicationScopeData.id,
        ds.IdpApplicationScopeData.externalId,
        ds.IdpApplicationScopeData.type,
        ds.IdpApplicationScopeData.isInherited,
        ds.IdpApplicationScopeData.providerId,
        ds.IdpApplicationScopeData.description,
    )
def list_trivial_fields_ScopeEdge(ds: DSLSchema):
    """ List all trivial fields of the ScopeEdge type """
    return (
    )
def list_trivial_fields_ScopeConnection(ds: DSLSchema):
    """ List all trivial fields of the ScopeConnection type """
    return (
    )
def list_trivial_fields_AccessReviewsGroupedByRevocationStatus(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewsGroupedByRevocationStatus type """
    return (
        ds.AccessReviewsGroupedByRevocationStatus.status,
        ds.AccessReviewsGroupedByRevocationStatus.count,
    )
def list_trivial_user_fields_AccessReviewsGroupedByRevocationStatus(ds: DSLSchema):
    """ List trivial fields of the AccessReviewsGroupedByRevocationStatus type accessible to USER role """
    return (
        ds.AccessReviewsGroupedByRevocationStatus.status,
        ds.AccessReviewsGroupedByRevocationStatus.count,
    )
def list_trivial_fields_AccessReviewsGroupedByStatusAndAiRecommendation(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewsGroupedByStatusAndAiRecommendation type """
    return (
        ds.AccessReviewsGroupedByStatusAndAiRecommendation.reviewStatus,
        ds.AccessReviewsGroupedByStatusAndAiRecommendation.aiRecommendation,
        ds.AccessReviewsGroupedByStatusAndAiRecommendation.count,
    )
def list_trivial_user_fields_AccessReviewsGroupedByStatusAndAiRecommendation(ds: DSLSchema):
    """ List trivial fields of the AccessReviewsGroupedByStatusAndAiRecommendation type accessible to USER role """
    return (
        ds.AccessReviewsGroupedByStatusAndAiRecommendation.reviewStatus,
        ds.AccessReviewsGroupedByStatusAndAiRecommendation.aiRecommendation,
        ds.AccessReviewsGroupedByStatusAndAiRecommendation.count,
    )
def list_trivial_fields_AccessReviewsGroupedByStatus(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewsGroupedByStatus type """
    return (
        ds.AccessReviewsGroupedByStatus.reviewStatus,
        ds.AccessReviewsGroupedByStatus.count,
    )
def list_trivial_user_fields_AccessReviewsGroupedByStatus(ds: DSLSchema):
    """ List trivial fields of the AccessReviewsGroupedByStatus type accessible to USER role """
    return (
        ds.AccessReviewsGroupedByStatus.reviewStatus,
        ds.AccessReviewsGroupedByStatus.count,
    )
def list_trivial_fields_AccessReviewsGroupedByEntitlementType(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewsGroupedByEntitlementType type """
    return (
        ds.AccessReviewsGroupedByEntitlementType.entitlementType,
        ds.AccessReviewsGroupedByEntitlementType.count,
    )
def list_trivial_user_fields_AccessReviewsGroupedByEntitlementType(ds: DSLSchema):
    """ List trivial fields of the AccessReviewsGroupedByEntitlementType type accessible to USER role """
    return (
        ds.AccessReviewsGroupedByEntitlementType.entitlementType,
        ds.AccessReviewsGroupedByEntitlementType.count,
    )
def list_trivial_fields_AccessReviewsGroupedByAiRecommendation(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewsGroupedByAiRecommendation type """
    return (
        ds.AccessReviewsGroupedByAiRecommendation.recommendation,
        ds.AccessReviewsGroupedByAiRecommendation.count,
    )
def list_trivial_user_fields_AccessReviewsGroupedByAiRecommendation(ds: DSLSchema):
    """ List trivial fields of the AccessReviewsGroupedByAiRecommendation type accessible to USER role """
    return (
        ds.AccessReviewsGroupedByAiRecommendation.recommendation,
        ds.AccessReviewsGroupedByAiRecommendation.count,
    )
def list_trivial_fields_AccessReviewsGroupedByScope(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewsGroupedByScope type """
    return (
        ds.AccessReviewsGroupedByScope.providerId,
        ds.AccessReviewsGroupedByScope.reviewStatus,
        ds.AccessReviewsGroupedByScope.count,
        ds.AccessReviewsGroupedByScope.accountId,
    )
def list_trivial_user_fields_AccessReviewsGroupedByScope(ds: DSLSchema):
    """ List trivial fields of the AccessReviewsGroupedByScope type accessible to USER role """
    return (
        ds.AccessReviewsGroupedByScope.providerId,
        ds.AccessReviewsGroupedByScope.reviewStatus,
        ds.AccessReviewsGroupedByScope.count,
        ds.AccessReviewsGroupedByScope.accountId,
    )
def list_trivial_fields_AccessReviewerCampaignsGroupedByStatus(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewerCampaignsGroupedByStatus type """
    return (
        ds.AccessReviewerCampaignsGroupedByStatus.status,
        ds.AccessReviewerCampaignsGroupedByStatus.count,
    )
def list_trivial_user_fields_AccessReviewerCampaignsGroupedByStatus(ds: DSLSchema):
    """ List trivial fields of the AccessReviewerCampaignsGroupedByStatus type accessible to USER role """
    return (
        ds.AccessReviewerCampaignsGroupedByStatus.status,
        ds.AccessReviewerCampaignsGroupedByStatus.count,
    )
def list_trivial_fields_AccessReviewerCampaignsGroupedByEntitlementType(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewerCampaignsGroupedByEntitlementType type """
    return (
        ds.AccessReviewerCampaignsGroupedByEntitlementType.type,
        ds.AccessReviewerCampaignsGroupedByEntitlementType.count,
    )
def list_trivial_fields_PolicyBindingOpsInsightsData(ds: DSLSchema):
    """ List all trivial fields of the PolicyBindingOpsInsightsData type """
    return (
        ds.PolicyBindingOpsInsightsData.type,
        ds.PolicyBindingOpsInsightsData.category,
    )
def list_trivial_user_fields_PolicyBindingOpsInsightsData(ds: DSLSchema):
    """ List trivial fields of the PolicyBindingOpsInsightsData type accessible to USER role """
    return (
        ds.PolicyBindingOpsInsightsData.type,
        ds.PolicyBindingOpsInsightsData.category,
    )
def list_trivial_fields_ResourceMutationEventsConnection(ds: DSLSchema):
    """ List all trivial fields of the ResourceMutationEventsConnection type """
    return (
    )
def list_trivial_fields_ResourceMutationEventsEdge(ds: DSLSchema):
    """ List all trivial fields of the ResourceMutationEventsEdge type """
    return (
    )
def list_trivial_fields_ResourceMutationEventNode(ds: DSLSchema):
    """ List all trivial fields of the ResourceMutationEventNode type """
    return (
        ds.ResourceMutationEventNode.scopeExternalId,
        ds.ResourceMutationEventNode.scopeExternalType,
        ds.ResourceMutationEventNode.eventId,
        ds.ResourceMutationEventNode.eventType,
        ds.ResourceMutationEventNode.eventTime,
        ds.ResourceMutationEventNode.eventData,
        ds.ResourceMutationEventNode.eventProcessingStartTime,
        ds.ResourceMutationEventNode.correlationId,
    )
def list_trivial_fields_GroupAccessData(ds: DSLSchema):
    """ List all trivial fields of the GroupAccessData type """
    return (
        ds.GroupAccessData.groupIds,
    )
def list_trivial_user_fields_GroupAccessData(ds: DSLSchema):
    """ List trivial fields of the GroupAccessData type accessible to USER role """
    return (
        ds.GroupAccessData.groupIds,
    )
def list_trivial_fields_RoleAccessData(ds: DSLSchema):
    """ List all trivial fields of the RoleAccessData type """
    return (
        ds.RoleAccessData.roleIds,
    )
def list_trivial_user_fields_RoleAccessData(ds: DSLSchema):
    """ List trivial fields of the RoleAccessData type accessible to USER role """
    return (
        ds.RoleAccessData.roleIds,
    )
def list_trivial_fields_AccountOpsInsightData(ds: DSLSchema):
    """ List all trivial fields of the AccountOpsInsightData type """
    return (
        ds.AccountOpsInsightData.type,
        ds.AccountOpsInsightData.category,
    )
def list_trivial_user_fields_AccountOpsInsightData(ds: DSLSchema):
    """ List trivial fields of the AccountOpsInsightData type accessible to USER role """
    return (
        ds.AccountOpsInsightData.type,
        ds.AccountOpsInsightData.category,
    )
def list_trivial_fields_ProviderOpsInsightData(ds: DSLSchema):
    """ List all trivial fields of the ProviderOpsInsightData type """
    return (
        ds.ProviderOpsInsightData.type,
        ds.ProviderOpsInsightData.category,
    )
def list_trivial_user_fields_ProviderOpsInsightData(ds: DSLSchema):
    """ List trivial fields of the ProviderOpsInsightData type accessible to USER role """
    return (
        ds.ProviderOpsInsightData.type,
        ds.ProviderOpsInsightData.category,
    )
def list_trivial_fields_PolicyOpsInsightData(ds: DSLSchema):
    """ List all trivial fields of the PolicyOpsInsightData type """
    return (
        ds.PolicyOpsInsightData.type,
        ds.PolicyOpsInsightData.category,
    )
def list_trivial_user_fields_PolicyOpsInsightData(ds: DSLSchema):
    """ List trivial fields of the PolicyOpsInsightData type accessible to USER role """
    return (
        ds.PolicyOpsInsightData.type,
    )
def list_trivial_fields_ServiceIdentityAccountPolicyOpsInsightData(ds: DSLSchema):
    """ List all trivial fields of the ServiceIdentityAccountPolicyOpsInsightData type """
    return (
        ds.ServiceIdentityAccountPolicyOpsInsightData.type,
        ds.ServiceIdentityAccountPolicyOpsInsightData.category,
    )
def list_trivial_user_fields_ServiceIdentityAccountPolicyOpsInsightData(ds: DSLSchema):
    """ List trivial fields of the ServiceIdentityAccountPolicyOpsInsightData type accessible to USER role """
    return (
        ds.ServiceIdentityAccountPolicyOpsInsightData.type,
    )
def list_trivial_fields_ConfiguredAssignmentOpsInsightData(ds: DSLSchema):
    """ List all trivial fields of the ConfiguredAssignmentOpsInsightData type """
    return (
        ds.ConfiguredAssignmentOpsInsightData.type,
        ds.ConfiguredAssignmentOpsInsightData.category,
        ds.ConfiguredAssignmentOpsInsightData.isAccepted,
    )
def list_trivial_fields_SuggestedAssetsConnection(ds: DSLSchema):
    """ List all trivial fields of the SuggestedAssetsConnection type """
    return (
    )
def list_trivial_fields_SuggestedAssetsEdge(ds: DSLSchema):
    """ List all trivial fields of the SuggestedAssetsEdge type """
    return (
    )
def list_trivial_fields_AssetsDataConnection(ds: DSLSchema):
    """ List all trivial fields of the AssetsDataConnection type """
    return (
    )
def list_trivial_fields_AssetsDataEdge(ds: DSLSchema):
    """ List all trivial fields of the AssetsDataEdge type """
    return (
    )
def list_trivial_fields_AssetData(ds: DSLSchema):
    """ List all trivial fields of the AssetData type """
    return (
        ds.AssetData.id,
        ds.AssetData.name,
        ds.AssetData.externalId,
        ds.AssetData.type,
    )
def list_trivial_user_fields_AssetData(ds: DSLSchema):
    """ List trivial fields of the AssetData type accessible to USER role """
    return (
        ds.AssetData.name,
        ds.AssetData.externalId,
        ds.AssetData.type,
    )
def list_trivial_fields_GroupedByPrincipal(ds: DSLSchema):
    """ List all trivial fields of the GroupedByPrincipal type """
    return (
        ds.GroupedByPrincipal.principal,
        ds.GroupedByPrincipal.count,
    )
def list_trivial_fields_AccessReviewToolSnapshot(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewToolSnapshot type """
    return (
        ds.AccessReviewToolSnapshot.name,
        ds.AccessReviewToolSnapshot.accessLevel,
        ds.AccessReviewToolSnapshot.riskLevel,
    )
def list_trivial_user_fields_AccessReviewToolSnapshot(ds: DSLSchema):
    """ List trivial fields of the AccessReviewToolSnapshot type accessible to USER role """
    return (
        ds.AccessReviewToolSnapshot.name,
        ds.AccessReviewToolSnapshot.accessLevel,
        ds.AccessReviewToolSnapshot.riskLevel,
    )

# End of file: andromeda/nonpublic/graph/as_gql_common.proto

# File: andromeda/nonpublic/graph/broker_service.proto
def list_trivial_fields_BrokerConnection(ds: DSLSchema):
    """ List all trivial fields of the BrokerConnection type """
    return (
    )
def list_trivial_fields_BrokersEdge(ds: DSLSchema):
    """ List all trivial fields of the BrokersEdge type """
    return (
    )
def list_trivial_fields_BrokerNode(ds: DSLSchema):
    """ List all trivial fields of the BrokerNode type """
    return (
        ds.BrokerNode.id,
        ds.BrokerNode.name,
        ds.BrokerNode.status,
        ds.BrokerNode.lastCheckedAt,
        ds.BrokerNode.lastConnectedAt,
        ds.BrokerNode.majorVersion,
        ds.BrokerNode.minorVersion,
        ds.BrokerNode.patchVersion,
        ds.BrokerNode.os,
        ds.BrokerNode.versionChangedAt,
    )
def list_trivial_fields_LastBrokerUpgrade(ds: DSLSchema):
    """ List all trivial fields of the LastBrokerUpgrade type """
    return (
        ds.LastBrokerUpgrade.state,
        ds.LastBrokerUpgrade.attemptedAt,
        ds.LastBrokerUpgrade.result,
        ds.LastBrokerUpgrade.version,
    )
def list_trivial_fields_BrokerProvidersConnection(ds: DSLSchema):
    """ List all trivial fields of the BrokerProvidersConnection type """
    return (
    )
def list_trivial_fields_BrokerProviderEdge(ds: DSLSchema):
    """ List all trivial fields of the BrokerProviderEdge type """
    return (
    )
def list_trivial_fields_BrokerProviderNode(ds: DSLSchema):
    """ List all trivial fields of the BrokerProviderNode type """
    return (
        ds.BrokerProviderNode.id,
        ds.BrokerProviderNode.name,
        ds.BrokerProviderNode.providerType,
        ds.BrokerProviderNode.isAccessible,
        ds.BrokerProviderNode.errorMessage,
        ds.BrokerProviderNode.lastCheckedAt,
        ds.BrokerProviderNode.errorCode,
        ds.BrokerProviderNode.availabilityStatus,
        ds.BrokerProviderNode.brokerId,
    )
def list_trivial_fields_BrokerCompatibilityInfo(ds: DSLSchema):
    """ List all trivial fields of the BrokerCompatibilityInfo type """
    return (
        ds.BrokerCompatibilityInfo.state,
        ds.BrokerCompatibilityInfo.message,
    )
def list_trivial_fields_ProviderBrokersConnection(ds: DSLSchema):
    """ List all trivial fields of the ProviderBrokersConnection type """
    return (
    )
def list_trivial_fields_ProviderBrokerEdge(ds: DSLSchema):
    """ List all trivial fields of the ProviderBrokerEdge type """
    return (
        ds.ProviderBrokerEdge.availabilityStatus,
        ds.ProviderBrokerEdge.availabilityStatusChangedAt,
        ds.ProviderBrokerEdge.providerId,
        ds.ProviderBrokerEdge.errorMessage,
        ds.ProviderBrokerEdge.errorCode,
        ds.ProviderBrokerEdge.lastCheckedAt,
    )
def list_trivial_fields_LastBrokerTask(ds: DSLSchema):
    """ List all trivial fields of the LastBrokerTask type """
    return (
        ds.LastBrokerTask.taskType,
        ds.LastBrokerTask.status,
        ds.LastBrokerTask.createdAt,
    )
def list_trivial_fields_ProviderHaState(ds: DSLSchema):
    """ List all trivial fields of the ProviderHaState type """
    return (
        ds.ProviderHaState.lastPromotedAt,
        ds.ProviderHaState.consecutiveFailoverCount,
    )

# End of file: andromeda/nonpublic/graph/broker_service.proto

# File: andromeda/nonpublic/graph/worker_registry_service.proto
def list_trivial_fields_WorkerRegistryConnection(ds: DSLSchema):
    """ List all trivial fields of the WorkerRegistryConnection type """
    return (
    )
def list_trivial_fields_WorkerRegistryEdge(ds: DSLSchema):
    """ List all trivial fields of the WorkerRegistryEdge type """
    return (
    )
def list_trivial_fields_WorkerRegistryNode(ds: DSLSchema):
    """ List all trivial fields of the WorkerRegistryNode type """
    return (
        ds.WorkerRegistryNode.id,
        ds.WorkerRegistryNode.name,
        ds.WorkerRegistryNode.providerId,
        ds.WorkerRegistryNode.updatedAt,
        ds.WorkerRegistryNode.createdAt,
    )
def list_trivial_fields_RegisteredWorkerConnection(ds: DSLSchema):
    """ List all trivial fields of the RegisteredWorkerConnection type """
    return (
    )
def list_trivial_fields_RegisteredWorkerEdge(ds: DSLSchema):
    """ List all trivial fields of the RegisteredWorkerEdge type """
    return (
    )
def list_trivial_fields_RegisteredWorkerNode(ds: DSLSchema):
    """ List all trivial fields of the RegisteredWorkerNode type """
    return (
        ds.RegisteredWorkerNode.id,
        ds.RegisteredWorkerNode.registryId,
        ds.RegisteredWorkerNode.firstName,
        ds.RegisteredWorkerNode.lastName,
        ds.RegisteredWorkerNode.email,
        ds.RegisteredWorkerNode.workerType,
        ds.RegisteredWorkerNode.status,
        ds.RegisteredWorkerNode.updatedAt,
        ds.RegisteredWorkerNode.createdAt,
        ds.RegisteredWorkerNode.country,
        ds.RegisteredWorkerNode.managerEmail,
        ds.RegisteredWorkerNode.startDate,
        ds.RegisteredWorkerNode.department,
        ds.RegisteredWorkerNode.organization,
        ds.RegisteredWorkerNode.contractId,
        ds.RegisteredWorkerNode.company,
        ds.RegisteredWorkerNode.managerIdentityId,
    )
def list_trivial_fields_WorkerContractConnection(ds: DSLSchema):
    """ List all trivial fields of the WorkerContractConnection type """
    return (
    )
def list_trivial_fields_WorkerContractEdge(ds: DSLSchema):
    """ List all trivial fields of the WorkerContractEdge type """
    return (
    )
def list_trivial_fields_WorkerContractNode(ds: DSLSchema):
    """ List all trivial fields of the WorkerContractNode type """
    return (
        ds.WorkerContractNode.id,
        ds.WorkerContractNode.registryId,
        ds.WorkerContractNode.name,
        ds.WorkerContractNode.vendorName,
        ds.WorkerContractNode.contractManagerEmail,
        ds.WorkerContractNode.contractManagerIdentityId,
        ds.WorkerContractNode.contractType,
        ds.WorkerContractNode.costCenter,
        ds.WorkerContractNode.startDate,
        ds.WorkerContractNode.endDate,
        ds.WorkerContractNode.updatedAt,
        ds.WorkerContractNode.createdAt,
    )

# End of file: andromeda/nonpublic/graph/worker_registry_service.proto

# File: andromeda/nonpublic/graph/agent_assignments.proto
def list_trivial_fields_AnySubjectPrincipal(ds: DSLSchema):
    """ List all trivial fields of the AnySubjectPrincipal type """
    return (
        ds.AnySubjectPrincipal.label,
    )
def list_trivial_fields_AnyRuntimePrincipal(ds: DSLSchema):
    """ List all trivial fields of the AnyRuntimePrincipal type """
    return (
        ds.AnyRuntimePrincipal.label,
    )
def list_trivial_fields_AgentBlueprintPrincipal(ds: DSLSchema):
    """ List all trivial fields of the AgentBlueprintPrincipal type """
    return (
        ds.AgentBlueprintPrincipal.id,
        ds.AgentBlueprintPrincipal.name,
        ds.AgentBlueprintPrincipal.platform,
        ds.AgentBlueprintPrincipal.externalId,
    )
def list_trivial_user_fields_AgentBlueprintPrincipal(ds: DSLSchema):
    """ List trivial fields of the AgentBlueprintPrincipal type accessible to USER role """
    return (
        ds.AgentBlueprintPrincipal.id,
        ds.AgentBlueprintPrincipal.name,
    )
def list_trivial_fields_SponsoredAgentsPrincipal(ds: DSLSchema):
    """ List all trivial fields of the SponsoredAgentsPrincipal type """
    return (
        ds.SponsoredAgentsPrincipal.platform,
    )
def list_trivial_fields_AgentConfiguredAssignment(ds: DSLSchema):
    """ List all trivial fields of the AgentConfiguredAssignment type """
    return (
        ds.AgentConfiguredAssignment.policyId,
        ds.AgentConfiguredAssignment.policyName,
        ds.AgentConfiguredAssignment.subjectPrincipalId,
        ds.AgentConfiguredAssignment.subjectPrincipalName,
        ds.AgentConfiguredAssignment.subjectPrincipalType,
        ds.AgentConfiguredAssignment.runtimePrincipalId,
        ds.AgentConfiguredAssignment.runtimePrincipalName,
        ds.AgentConfiguredAssignment.runtimePrincipalType,
        ds.AgentConfiguredAssignment.policyType,
        ds.AgentConfiguredAssignment.blastRisk,
        ds.AgentConfiguredAssignment.bindingRisk,
        ds.AgentConfiguredAssignment.bindingRiskLevel,
        ds.AgentConfiguredAssignment.governance,
        ds.AgentConfiguredAssignment.externalId,
        ds.AgentConfiguredAssignment.bundleBindingId,
        ds.AgentConfiguredAssignment.bundleId,
        ds.AgentConfiguredAssignment.bundleName,
        ds.AgentConfiguredAssignment.bindingSource,
        ds.AgentConfiguredAssignment.sponsoredBySubject,
        ds.AgentConfiguredAssignment.sponsoredAgentPlatform,
    )
def list_trivial_user_fields_AgentConfiguredAssignment(ds: DSLSchema):
    """ List trivial fields of the AgentConfiguredAssignment type accessible to USER role """
    return (
        ds.AgentConfiguredAssignment.policyId,
        ds.AgentConfiguredAssignment.policyName,
        ds.AgentConfiguredAssignment.subjectPrincipalId,
        ds.AgentConfiguredAssignment.subjectPrincipalName,
        ds.AgentConfiguredAssignment.subjectPrincipalType,
        ds.AgentConfiguredAssignment.runtimePrincipalId,
        ds.AgentConfiguredAssignment.runtimePrincipalName,
        ds.AgentConfiguredAssignment.runtimePrincipalType,
        ds.AgentConfiguredAssignment.policyType,
        ds.AgentConfiguredAssignment.blastRisk,
        ds.AgentConfiguredAssignment.bindingRisk,
        ds.AgentConfiguredAssignment.bindingRiskLevel,
        ds.AgentConfiguredAssignment.governance,
        ds.AgentConfiguredAssignment.externalId,
        ds.AgentConfiguredAssignment.bundleBindingId,
        ds.AgentConfiguredAssignment.bundleId,
        ds.AgentConfiguredAssignment.bundleName,
        ds.AgentConfiguredAssignment.bindingSource,
        ds.AgentConfiguredAssignment.sponsoredBySubject,
        ds.AgentConfiguredAssignment.sponsoredAgentPlatform,
    )
def list_trivial_fields_AgentConfiguredAssignmentEdge(ds: DSLSchema):
    """ List all trivial fields of the AgentConfiguredAssignmentEdge type """
    return (
    )
def list_trivial_fields_AgentConfiguredAssignmentConnection(ds: DSLSchema):
    """ List all trivial fields of the AgentConfiguredAssignmentConnection type """
    return (
    )
def list_trivial_fields_AgentResolvedAssignment(ds: DSLSchema):
    """ List all trivial fields of the AgentResolvedAssignment type """
    return (
        ds.AgentResolvedAssignment.policyId,
        ds.AgentResolvedAssignment.policyName,
        ds.AgentResolvedAssignment.userId,
        ds.AgentResolvedAssignment.userName,
        ds.AgentResolvedAssignment.agentInstanceId,
        ds.AgentResolvedAssignment.agentInstanceName,
        ds.AgentResolvedAssignment.policyType,
        ds.AgentResolvedAssignment.blastRisk,
        ds.AgentResolvedAssignment.governance,
    )
def list_trivial_user_fields_AgentResolvedAssignment(ds: DSLSchema):
    """ List trivial fields of the AgentResolvedAssignment type accessible to USER role """
    return (
        ds.AgentResolvedAssignment.policyId,
        ds.AgentResolvedAssignment.policyName,
        ds.AgentResolvedAssignment.userId,
        ds.AgentResolvedAssignment.userName,
        ds.AgentResolvedAssignment.agentInstanceId,
        ds.AgentResolvedAssignment.agentInstanceName,
        ds.AgentResolvedAssignment.policyType,
        ds.AgentResolvedAssignment.blastRisk,
        ds.AgentResolvedAssignment.governance,
    )
def list_trivial_fields_AgentConfiguredAssignmentRollup(ds: DSLSchema):
    """ List all trivial fields of the AgentConfiguredAssignmentRollup type """
    return (
        ds.AgentConfiguredAssignmentRollup.policyId,
        ds.AgentConfiguredAssignmentRollup.policyName,
        ds.AgentConfiguredAssignmentRollup.runtimePrincipalId,
        ds.AgentConfiguredAssignmentRollup.runtimePrincipalName,
        ds.AgentConfiguredAssignmentRollup.runtimePrincipalType,
        ds.AgentConfiguredAssignmentRollup.subjectPrincipalCount,
        ds.AgentConfiguredAssignmentRollup.sponsoredBySubject,
        ds.AgentConfiguredAssignmentRollup.sponsoredAgentPlatform,
        ds.AgentConfiguredAssignmentRollup.policyType,
        ds.AgentConfiguredAssignmentRollup.blastRisk,
        ds.AgentConfiguredAssignmentRollup.governance,
    )
def list_trivial_user_fields_AgentConfiguredAssignmentRollup(ds: DSLSchema):
    """ List trivial fields of the AgentConfiguredAssignmentRollup type accessible to USER role """
    return (
        ds.AgentConfiguredAssignmentRollup.policyId,
        ds.AgentConfiguredAssignmentRollup.policyName,
        ds.AgentConfiguredAssignmentRollup.runtimePrincipalId,
        ds.AgentConfiguredAssignmentRollup.runtimePrincipalName,
        ds.AgentConfiguredAssignmentRollup.runtimePrincipalType,
        ds.AgentConfiguredAssignmentRollup.subjectPrincipalCount,
        ds.AgentConfiguredAssignmentRollup.sponsoredBySubject,
        ds.AgentConfiguredAssignmentRollup.sponsoredAgentPlatform,
        ds.AgentConfiguredAssignmentRollup.policyType,
        ds.AgentConfiguredAssignmentRollup.blastRisk,
        ds.AgentConfiguredAssignmentRollup.governance,
    )
def list_trivial_fields_AgentConfiguredAssignmentRollupEdge(ds: DSLSchema):
    """ List all trivial fields of the AgentConfiguredAssignmentRollupEdge type """
    return (
    )
def list_trivial_fields_AgentConfiguredAssignmentRollupConnection(ds: DSLSchema):
    """ List all trivial fields of the AgentConfiguredAssignmentRollupConnection type """
    return (
    )

# End of file: andromeda/nonpublic/graph/agent_assignments.proto

# File: andromeda/nonpublic/graph/events_service.proto
def list_trivial_fields_AndromedaEventsConnection(ds: DSLSchema):
    """ List all trivial fields of the AndromedaEventsConnection type """
    return (
    )
def list_trivial_fields_AndromedaEventsEdge(ds: DSLSchema):
    """ List all trivial fields of the AndromedaEventsEdge type """
    return (
    )
def list_trivial_fields_AndromedaEventsNode(ds: DSLSchema):
    """ List all trivial fields of the AndromedaEventsNode type """
    return (
        ds.AndromedaEventsNode.id,
        ds.AndromedaEventsNode.type,
        ds.AndromedaEventsNode.name,
        ds.AndromedaEventsNode.time,
        ds.AndromedaEventsNode.actor,
        ds.AndromedaEventsNode.level,
        ds.AndromedaEventsNode.subtype,
        ds.AndromedaEventsNode.data,
        ds.AndromedaEventsNode.eventPrimaryKey,
        ds.AndromedaEventsNode.actingVia,
    )
def list_trivial_user_fields_AndromedaEventsNode(ds: DSLSchema):
    """ List trivial fields of the AndromedaEventsNode type accessible to USER role """
    return (
        ds.AndromedaEventsNode.id,
        ds.AndromedaEventsNode.type,
        ds.AndromedaEventsNode.name,
        ds.AndromedaEventsNode.time,
        ds.AndromedaEventsNode.actor,
        ds.AndromedaEventsNode.level,
        ds.AndromedaEventsNode.subtype,
        ds.AndromedaEventsNode.data,
        ds.AndromedaEventsNode.eventPrimaryKey,
        ds.AndromedaEventsNode.actingVia,
    )

# End of file: andromeda/nonpublic/graph/events_service.proto

# File: andromeda/nonpublic/graph/external_license_service.proto
def list_trivial_fields_ExternalLicenseData(ds: DSLSchema):
    """ List all trivial fields of the ExternalLicenseData type """
    return (
        ds.ExternalLicenseData.id,
        ds.ExternalLicenseData.externalId,
        ds.ExternalLicenseData.developerLabel,
        ds.ExternalLicenseData.licenseName,
        ds.ExternalLicenseData.externalLicenseType,
        ds.ExternalLicenseData.appliesTo,
        ds.ExternalLicenseData.prepaidUnitsEnabled,
        ds.ExternalLicenseData.consumedUnits,
        ds.ExternalLicenseData.licenseStatus,
    )
def list_trivial_fields_ExternalLicenseEdge(ds: DSLSchema):
    """ List all trivial fields of the ExternalLicenseEdge type """
    return (
    )
def list_trivial_fields_ExternalLicenseConnection(ds: DSLSchema):
    """ List all trivial fields of the ExternalLicenseConnection type """
    return (
    )

# End of file: andromeda/nonpublic/graph/external_license_service.proto

# File: andromeda/nonpublic/graph/agent_instance.proto
def list_trivial_fields_AgentInstance(ds: DSLSchema):
    """ List all trivial fields of the AgentInstance type """
    return (
        ds.AgentInstance.id,
        ds.AgentInstance.name,
        ds.AgentInstance.providerId,
        ds.AgentInstance.accountId,
        ds.AgentInstance.externalId,
        ds.AgentInstance.externalResourceType,
        ds.AgentInstance.createdAt,
        ds.AgentInstance.supportsAgentToAgent,
        ds.AgentInstance.peerKey,
        ds.AgentInstance.agentToAgentAuthorizationSchemes,
    )
def list_trivial_user_fields_AgentInstance(ds: DSLSchema):
    """ List trivial fields of the AgentInstance type accessible to USER role """
    return (
        ds.AgentInstance.id,
        ds.AgentInstance.name,
        ds.AgentInstance.supportsAgentToAgent,
        ds.AgentInstance.peerKey,
        ds.AgentInstance.agentToAgentAuthorizationSchemes,
    )

# End of file: andromeda/nonpublic/graph/agent_instance.proto

# File: andromeda/nonpublic/graph/recommendation_service.proto
def list_trivial_fields_RecommendationConnection(ds: DSLSchema):
    """ List all trivial fields of the RecommendationConnection type """
    return (
    )
def list_trivial_fields_RecommendationEdge(ds: DSLSchema):
    """ List all trivial fields of the RecommendationEdge type """
    return (
    )
def list_trivial_fields_RecommendationNode(ds: DSLSchema):
    """ List all trivial fields of the RecommendationNode type """
    return (
        ds.RecommendationNode.id,
        ds.RecommendationNode.recommendation,
        ds.RecommendationNode.createdAt,
        ds.RecommendationNode.internalType,
        ds.RecommendationNode.state,
        ds.RecommendationNode.severity,
        ds.RecommendationNode.category,
        ds.RecommendationNode.type,
        ds.RecommendationNode.context,
        ds.RecommendationNode.count,
        ds.RecommendationNode.snoozedUntil,
    )
def list_trivial_fields_RecommendationOrigin(ds: DSLSchema):
    """ List all trivial fields of the RecommendationOrigin type """
    return (
        ds.RecommendationOrigin.providerId,
        ds.RecommendationOrigin.providerName,
        ds.RecommendationOrigin.providerType,
        ds.RecommendationOrigin.accountId,
        ds.RecommendationOrigin.accountName,
        ds.RecommendationOrigin.accountMode,
    )
def list_trivial_fields_RecommendationsGroupedBySeverity(ds: DSLSchema):
    """ List all trivial fields of the RecommendationsGroupedBySeverity type """
    return (
        ds.RecommendationsGroupedBySeverity.severity,
        ds.RecommendationsGroupedBySeverity.count,
    )

# End of file: andromeda/nonpublic/graph/recommendation_service.proto

# File: andromeda/nonpublic/graph/account_service.proto
def list_trivial_fields_PolicyEligibilityMapping(ds: DSLSchema):
    """ List all trivial fields of the PolicyEligibilityMapping type """
    return (
        ds.PolicyEligibilityMapping.eligibilityId,
        ds.PolicyEligibilityMapping.accountId,
        ds.PolicyEligibilityMapping.accountName,
        ds.PolicyEligibilityMapping.accountMode,
        ds.PolicyEligibilityMapping.status,
        ds.PolicyEligibilityMapping.eligibilityType,
        ds.PolicyEligibilityMapping.eligibilityName,
    )
def list_trivial_fields_PolicyEligibilityMappingEdge(ds: DSLSchema):
    """ List all trivial fields of the PolicyEligibilityMappingEdge type """
    return (
    )
def list_trivial_fields_PolicyEligibilityMappingsConnection(ds: DSLSchema):
    """ List all trivial fields of the PolicyEligibilityMappingsConnection type """
    return (
    )
def list_trivial_fields_Account(ds: DSLSchema):
    """ List all trivial fields of the Account type """
    return (
        ds.Account.id,
        ds.Account.name,
        ds.Account.mode,
        ds.Account.lspEnabled,
        ds.Account.accountType,
        ds.Account.accountCategory,
        ds.Account.risk,
        ds.Account.riskLevel,
        ds.Account.isRiskComputed,
        ds.Account.sensitive,
        ds.Account.environment,
        ds.Account.contactEmails,
        ds.Account.criticality,
        ds.Account.createDate,
        ds.Account.isManagementAccount,
        ds.Account.providerId,
        ds.Account.ownerIds,
        ds.Account.providerAccountId,
        ds.Account.providerType,
        ds.Account.originCreatedAt,
        ds.Account.originUpdatedAt,
        ds.Account.updatedAt,
    )
def list_trivial_user_fields_Account(ds: DSLSchema):
    """ List trivial fields of the Account type accessible to USER role """
    return (
        ds.Account.id,
        ds.Account.name,
        ds.Account.mode,
        ds.Account.sensitive,
        ds.Account.environment,
        ds.Account.criticality,
        ds.Account.providerId,
        ds.Account.providerAccountId,
    )
def list_trivial_fields_AccountIdentitiesConnection(ds: DSLSchema):
    """ List all trivial fields of the AccountIdentitiesConnection type """
    return (
    )
def list_trivial_fields_AccountIdentityEdge(ds: DSLSchema):
    """ List all trivial fields of the AccountIdentityEdge type """
    return (
    )
def list_trivial_fields_AccountServiceIdentitiesConnection(ds: DSLSchema):
    """ List all trivial fields of the AccountServiceIdentitiesConnection type """
    return (
        ds.AccountServiceIdentitiesConnection.serviceIdentityIds,
    )
def list_trivial_fields_AccountServiceIdentityEdge(ds: DSLSchema):
    """ List all trivial fields of the AccountServiceIdentityEdge type """
    return (
    )
def list_trivial_fields_ResourceGroupConnection(ds: DSLSchema):
    """ List all trivial fields of the ResourceGroupConnection type """
    return (
    )
def list_trivial_fields_ResourceGroupEdge(ds: DSLSchema):
    """ List all trivial fields of the ResourceGroupEdge type """
    return (
    )
def list_trivial_fields_ResourceGroup(ds: DSLSchema):
    """ List all trivial fields of the ResourceGroup type """
    return (
        ds.ResourceGroup.id,
        ds.ResourceGroup.name,
        ds.ResourceGroup.externalId,
        ds.ResourceGroup.connectionString,
        ds.ResourceGroup.updatedAt,
        ds.ResourceGroup.originCreatedAt,
        ds.ResourceGroup.originUpdatedAt,
    )
def list_trivial_user_fields_ResourceGroup(ds: DSLSchema):
    """ List trivial fields of the ResourceGroup type accessible to USER role """
    return (
        ds.ResourceGroup.name,
        ds.ResourceGroup.externalId,
    )
def list_trivial_fields_ResourceGroupTag(ds: DSLSchema):
    """ List all trivial fields of the ResourceGroupTag type """
    return (
        ds.ResourceGroupTag.key,
        ds.ResourceGroupTag.values,
    )
def list_trivial_user_fields_ResourceGroupTag(ds: DSLSchema):
    """ List trivial fields of the ResourceGroupTag type accessible to USER role """
    return (
        ds.ResourceGroupTag.key,
        ds.ResourceGroupTag.values,
    )
def list_trivial_fields_PoliciesSignificanceData(ds: DSLSchema):
    """ List all trivial fields of the PoliciesSignificanceData type """
    return (
        ds.PoliciesSignificanceData.policyUsedByMultipleNonHumanIdentitiesCount,
        ds.PoliciesSignificanceData.policyUnused30To90DaysCount,
        ds.PoliciesSignificanceData.policyUnused90To180DaysCount,
        ds.PoliciesSignificanceData.policyUnused180To365DaysCount,
        ds.PoliciesSignificanceData.policyUnused365DaysPlusCount,
        ds.PoliciesSignificanceData.notAllPolicyAssignmentsUsed365DaysPlusCount,
        ds.PoliciesSignificanceData.policyOverProvisionedCount,
        ds.PoliciesSignificanceData.policiesWithAdminPrivilegeCount,
    )
def list_trivial_fields_AccountPolicyDataEdge(ds: DSLSchema):
    """ List all trivial fields of the AccountPolicyDataEdge type """
    return (
    )
def list_trivial_fields_PolicyOutgoingTrustsSummary(ds: DSLSchema):
    """ List all trivial fields of the PolicyOutgoingTrustsSummary type """
    return (
        ds.PolicyOutgoingTrustsSummary.sourceAccountCount,
        ds.PolicyOutgoingTrustsSummary.crossAccountCount,
    )
def list_trivial_fields_AccountPolicyData(ds: DSLSchema):
    """ List all trivial fields of the AccountPolicyData type """
    return (
        ds.AccountPolicyData.policyId,
        ds.AccountPolicyData.policyName,
        ds.AccountPolicyData.policyDescription,
        ds.AccountPolicyData.policyAssignmentType,
        ds.AccountPolicyData.policyType,
        ds.AccountPolicyData.blastRisk,
        ds.AccountPolicyData.blastRiskLevel,
        ds.AccountPolicyData.isBlastRiskComputed,
        ds.AccountPolicyData.isActive,
        ds.AccountPolicyData.hasAdminPermissions,
        ds.AccountPolicyData.policyLastUsedAt,
        ds.AccountPolicyData.policyLastUsedAtDataSource,
        ds.AccountPolicyData.isLsp,
        ds.AccountPolicyData.accountId,
        ds.AccountPolicyData.accountName,
        ds.AccountPolicyData.accountMode,
        ds.AccountPolicyData.isAdminPolicy,
        ds.AccountPolicyData.numberOfIdentitiesWithPolicyAccess,
        ds.AccountPolicyData.roleTrustDocument,
        ds.AccountPolicyData.externalId,
        ds.AccountPolicyData.originCreatedAt,
        ds.AccountPolicyData.originUpdatedAt,
    )
def list_trivial_user_fields_AccountPolicyData(ds: DSLSchema):
    """ List trivial fields of the AccountPolicyData type accessible to USER role """
    return (
        ds.AccountPolicyData.policyId,
        ds.AccountPolicyData.policyName,
        ds.AccountPolicyData.policyDescription,
        ds.AccountPolicyData.policyType,
        ds.AccountPolicyData.blastRisk,
        ds.AccountPolicyData.blastRiskLevel,
        ds.AccountPolicyData.accountId,
        ds.AccountPolicyData.accountName,
        ds.AccountPolicyData.accountMode,
        ds.AccountPolicyData.roleTrustDocument,
        ds.AccountPolicyData.externalId,
        ds.AccountPolicyData.originCreatedAt,
        ds.AccountPolicyData.originUpdatedAt,
    )
def list_trivial_fields_RoleServiceDataConnection(ds: DSLSchema):
    """ List all trivial fields of the RoleServiceDataConnection type """
    return (
    )
def list_trivial_fields_RoleServiceDataEdge(ds: DSLSchema):
    """ List all trivial fields of the RoleServiceDataEdge type """
    return (
    )
def list_trivial_fields_RoleServiceData(ds: DSLSchema):
    """ List all trivial fields of the RoleServiceData type """
    return (
        ds.RoleServiceData.serviceType,
    )
def list_trivial_user_fields_RoleServiceData(ds: DSLSchema):
    """ List trivial fields of the RoleServiceData type accessible to USER role """
    return (
        ds.RoleServiceData.serviceType,
    )
def list_trivial_fields_AccountPoliciesDataConnection(ds: DSLSchema):
    """ List all trivial fields of the AccountPoliciesDataConnection type """
    return (
        ds.AccountPoliciesDataConnection.policyIds,
    )
def list_trivial_user_fields_AccountPoliciesDataConnection(ds: DSLSchema):
    """ List trivial fields of the AccountPoliciesDataConnection type accessible to USER role """
    return (
        ds.AccountPoliciesDataConnection.policyIds,
    )
def list_trivial_fields_AccountPolicyIdentityBinding(ds: DSLSchema):
    """ List all trivial fields of the AccountPolicyIdentityBinding type """
    return (
        ds.AccountPolicyIdentityBinding.accountId,
        ds.AccountPolicyIdentityBinding.accountName,
        ds.AccountPolicyIdentityBinding.accountMode,
        ds.AccountPolicyIdentityBinding.externalBindingId,
    )
def list_trivial_fields_AccountPolicyIdentityBindingEdge(ds: DSLSchema):
    """ List all trivial fields of the AccountPolicyIdentityBindingEdge type """
    return (
    )
def list_trivial_fields_AccountPolicyUserResolvedAssignmentEdge(ds: DSLSchema):
    """ List all trivial fields of the AccountPolicyUserResolvedAssignmentEdge type """
    return (
    )
def list_trivial_fields_AccountPolicyUserResolvedAssignment(ds: DSLSchema):
    """ List all trivial fields of the AccountPolicyUserResolvedAssignment type """
    return (
        ds.AccountPolicyUserResolvedAssignment.providerName,
        ds.AccountPolicyUserResolvedAssignment.accountId,
        ds.AccountPolicyUserResolvedAssignment.accountName,
        ds.AccountPolicyUserResolvedAssignment.accountMode,
        ds.AccountPolicyUserResolvedAssignment.policyId,
        ds.AccountPolicyUserResolvedAssignment.roleName,
        ds.AccountPolicyUserResolvedAssignment.policyBindingLastUsedAt,
        ds.AccountPolicyUserResolvedAssignment.userId,
        ds.AccountPolicyUserResolvedAssignment.identityId,
        ds.AccountPolicyUserResolvedAssignment.principalUsername,
        ds.AccountPolicyUserResolvedAssignment.principalType,
        ds.AccountPolicyUserResolvedAssignment.policyType,
        ds.AccountPolicyUserResolvedAssignment.blastRisk,
        ds.AccountPolicyUserResolvedAssignment.blastRiskLevel,
    )
def list_trivial_user_fields_AccountPolicyUserResolvedAssignment(ds: DSLSchema):
    """ List trivial fields of the AccountPolicyUserResolvedAssignment type accessible to USER role """
    return (
        ds.AccountPolicyUserResolvedAssignment.accountId,
        ds.AccountPolicyUserResolvedAssignment.accountName,
        ds.AccountPolicyUserResolvedAssignment.accountMode,
        ds.AccountPolicyUserResolvedAssignment.roleName,
        ds.AccountPolicyUserResolvedAssignment.userId,
        ds.AccountPolicyUserResolvedAssignment.principalUsername,
        ds.AccountPolicyUserResolvedAssignment.principalType,
        ds.AccountPolicyUserResolvedAssignment.blastRisk,
        ds.AccountPolicyUserResolvedAssignment.blastRiskLevel,
    )
def list_trivial_fields_ResourcesDataConnection(ds: DSLSchema):
    """ List all trivial fields of the ResourcesDataConnection type """
    return (
    )
def list_trivial_fields_ResourceDataEdge(ds: DSLSchema):
    """ List all trivial fields of the ResourceDataEdge type """
    return (
    )
def list_trivial_fields_ResourceData(ds: DSLSchema):
    """ List all trivial fields of the ResourceData type """
    return (
        ds.ResourceData.serviceType,
        ds.ResourceData.allResources,
        ds.ResourceData.andromedaSupportEnabled,
        ds.ResourceData.discoveredFrom,
    )
def list_trivial_user_fields_ResourceData(ds: DSLSchema):
    """ List trivial fields of the ResourceData type accessible to USER role """
    return (
        ds.ResourceData.serviceType,
        ds.ResourceData.allResources,
    )
def list_trivial_fields_ResourcePermissionsDataConnection(ds: DSLSchema):
    """ List all trivial fields of the ResourcePermissionsDataConnection type """
    return (
    )
def list_trivial_fields_ResourcePermissionsDataEdge(ds: DSLSchema):
    """ List all trivial fields of the ResourcePermissionsDataEdge type """
    return (
    )
def list_trivial_fields_ResourcesData(ds: DSLSchema):
    """ List all trivial fields of the ResourcesData type """
    return (
        ds.ResourcesData.allResources,
    )
def list_trivial_fields_ResourcePermissionsData(ds: DSLSchema):
    """ List all trivial fields of the ResourcePermissionsData type """
    return (
        ds.ResourcePermissionsData.allPermissions,
        ds.ResourcePermissionsData.blastRisk,
        ds.ResourcePermissionsData.blastRiskLevel,
    )
def list_trivial_fields_ResourceInstancesConnection(ds: DSLSchema):
    """ List all trivial fields of the ResourceInstancesConnection type """
    return (
    )
def list_trivial_fields_ResourceInstanceEdge(ds: DSLSchema):
    """ List all trivial fields of the ResourceInstanceEdge type """
    return (
    )
def list_trivial_fields_ResourceInstance(ds: DSLSchema):
    """ List all trivial fields of the ResourceInstance type """
    return (
        ds.ResourceInstance.externalId,
        ds.ResourceInstance.region,
        ds.ResourceInstance.resourceFound,
        ds.ResourceInstance.name,
        ds.ResourceInstance.id,
        ds.ResourceInstance.accessibility,
    )
def list_trivial_user_fields_ResourceInstance(ds: DSLSchema):
    """ List trivial fields of the ResourceInstance type accessible to USER role """
    return (
        ds.ResourceInstance.externalId,
        ds.ResourceInstance.region,
        ds.ResourceInstance.resourceFound,
        ds.ResourceInstance.name,
        ds.ResourceInstance.id,
        ds.ResourceInstance.accessibility,
    )
def list_trivial_fields_AccountPolicyUserResolvedAssignmentsConnection(ds: DSLSchema):
    """ List all trivial fields of the AccountPolicyUserResolvedAssignmentsConnection type """
    return (
    )
def list_trivial_fields_AccountPolicyIdentityBindingsConnection(ds: DSLSchema):
    """ List all trivial fields of the AccountPolicyIdentityBindingsConnection type """
    return (
    )
def list_trivial_fields_AccountsGroupedBySignificance(ds: DSLSchema):
    """ List all trivial fields of the AccountsGroupedBySignificance type """
    return (
        ds.AccountsGroupedBySignificance.type,
        ds.AccountsGroupedBySignificance.category,
        ds.AccountsGroupedBySignificance.count,
    )
def list_trivial_fields_AccountsGroupedByRiskLevel(ds: DSLSchema):
    """ List all trivial fields of the AccountsGroupedByRiskLevel type """
    return (
        ds.AccountsGroupedByRiskLevel.riskLevel,
        ds.AccountsGroupedByRiskLevel.count,
    )
def list_trivial_fields_AccountsGroupedByMode(ds: DSLSchema):
    """ List all trivial fields of the AccountsGroupedByMode type """
    return (
        ds.AccountsGroupedByMode.mode,
        ds.AccountsGroupedByMode.count,
    )
def list_trivial_fields_AccountsGroupedByEnvironment(ds: DSLSchema):
    """ List all trivial fields of the AccountsGroupedByEnvironment type """
    return (
        ds.AccountsGroupedByEnvironment.environment,
        ds.AccountsGroupedByEnvironment.count,
    )
def list_trivial_fields_AccountsGroupedBySensitivity(ds: DSLSchema):
    """ List all trivial fields of the AccountsGroupedBySensitivity type """
    return (
        ds.AccountsGroupedBySensitivity.sensitive,
        ds.AccountsGroupedBySensitivity.count,
    )
def list_trivial_fields_AccountsGroupedByCriticality(ds: DSLSchema):
    """ List all trivial fields of the AccountsGroupedByCriticality type """
    return (
        ds.AccountsGroupedByCriticality.criticality,
        ds.AccountsGroupedByCriticality.count,
    )
def list_trivial_fields_AccountsGroupedByCriticalitySensitivityRiskLevel(ds: DSLSchema):
    """ List all trivial fields of the AccountsGroupedByCriticalitySensitivityRiskLevel type """
    return (
        ds.AccountsGroupedByCriticalitySensitivityRiskLevel.riskLevel,
        ds.AccountsGroupedByCriticalitySensitivityRiskLevel.criticality,
        ds.AccountsGroupedByCriticalitySensitivityRiskLevel.sensitive,
        ds.AccountsGroupedByCriticalitySensitivityRiskLevel.count,
    )
def list_trivial_fields_AccountsSummary(ds: DSLSchema):
    """ List all trivial fields of the AccountsSummary type """
    return (
    )
def list_trivial_fields_AccountIdentitiesSummary(ds: DSLSchema):
    """ List all trivial fields of the AccountIdentitiesSummary type """
    return (
    )
def list_trivial_fields_AccountServiceIdentitiesSummary(ds: DSLSchema):
    """ List all trivial fields of the AccountServiceIdentitiesSummary type """
    return (
    )
def list_trivial_fields_AccountIdentitiesOriginSummary(ds: DSLSchema):
    """ List all trivial fields of the AccountIdentitiesOriginSummary type """
    return (
        ds.AccountIdentitiesOriginSummary.originType,
        ds.AccountIdentitiesOriginSummary.count,
    )
def list_trivial_fields_AccountPoliciesSummary(ds: DSLSchema):
    """ List all trivial fields of the AccountPoliciesSummary type """
    return (
    )
def list_trivial_fields_AccountPolicyUsageSummary(ds: DSLSchema):
    """ List all trivial fields of the AccountPolicyUsageSummary type """
    return (
        ds.AccountPolicyUsageSummary.interval,
        ds.AccountPolicyUsageSummary.count,
    )
def list_trivial_fields_AccountPolicyUsage(ds: DSLSchema):
    """ List all trivial fields of the AccountPolicyUsage type """
    return (
        ds.AccountPolicyUsage.unused,
        ds.AccountPolicyUsage.used,
        ds.AccountPolicyUsage.untracked,
    )
def list_trivial_fields_AccountIdentitiesGroupedByBlastRiskLevel(ds: DSLSchema):
    """ List all trivial fields of the AccountIdentitiesGroupedByBlastRiskLevel type """
    return (
        ds.AccountIdentitiesGroupedByBlastRiskLevel.blastRiskLevel,
        ds.AccountIdentitiesGroupedByBlastRiskLevel.count,
    )
def list_trivial_fields_AccountIdentitiesGroupedByBlastRiskLevelAndHrType(ds: DSLSchema):
    """ List all trivial fields of the AccountIdentitiesGroupedByBlastRiskLevelAndHrType type """
    return (
        ds.AccountIdentitiesGroupedByBlastRiskLevelAndHrType.hrType,
        ds.AccountIdentitiesGroupedByBlastRiskLevelAndHrType.blastRiskLevel,
        ds.AccountIdentitiesGroupedByBlastRiskLevelAndHrType.count,
    )
def list_trivial_fields_AccountIdentitiesGroupedByHighBlastRiskIdentitiesChanges(ds: DSLSchema):
    """ List all trivial fields of the AccountIdentitiesGroupedByHighBlastRiskIdentitiesChanges type """
    return (
        ds.AccountIdentitiesGroupedByHighBlastRiskIdentitiesChanges.changeType,
        ds.AccountIdentitiesGroupedByHighBlastRiskIdentitiesChanges.count,
    )
def list_trivial_fields_PoliciesGroupedByRiskLevel(ds: DSLSchema):
    """ List all trivial fields of the PoliciesGroupedByRiskLevel type """
    return (
        ds.PoliciesGroupedByRiskLevel.riskLevel,
        ds.PoliciesGroupedByRiskLevel.count,
    )
def list_trivial_fields_AccountIdentitiesGroupedByBlastRiskLevelAndServiceIdentityType(ds: DSLSchema):
    """ List all trivial fields of the AccountIdentitiesGroupedByBlastRiskLevelAndServiceIdentityType type """
    return (
        ds.AccountIdentitiesGroupedByBlastRiskLevelAndServiceIdentityType.serviceIdentityType,
        ds.AccountIdentitiesGroupedByBlastRiskLevelAndServiceIdentityType.blastRiskLevel,
        ds.AccountIdentitiesGroupedByBlastRiskLevelAndServiceIdentityType.count,
    )
def list_trivial_fields_AccountServiceIdentitiesGroupedBySignificance(ds: DSLSchema):
    """ List all trivial fields of the AccountServiceIdentitiesGroupedBySignificance type """
    return (
        ds.AccountServiceIdentitiesGroupedBySignificance.significance,
        ds.AccountServiceIdentitiesGroupedBySignificance.count,
        ds.AccountServiceIdentitiesGroupedBySignificance.acceptedCount,
    )
def list_trivial_fields_AccountIdentitiesGroupedBySignificance(ds: DSLSchema):
    """ List all trivial fields of the AccountIdentitiesGroupedBySignificance type """
    return (
        ds.AccountIdentitiesGroupedBySignificance.significance,
        ds.AccountIdentitiesGroupedBySignificance.count,
        ds.AccountIdentitiesGroupedBySignificance.acceptedCount,
    )
def list_trivial_fields_IdentitiesOriginTypeSummary(ds: DSLSchema):
    """ List all trivial fields of the IdentitiesOriginTypeSummary type """
    return (
        ds.IdentitiesOriginTypeSummary.identityOriginType,
        ds.IdentitiesOriginTypeSummary.count,
    )
def list_trivial_fields_PoliciesGroupedBySignificance(ds: DSLSchema):
    """ List all trivial fields of the PoliciesGroupedBySignificance type """
    return (
        ds.PoliciesGroupedBySignificance.significance,
        ds.PoliciesGroupedBySignificance.count,
    )
def list_trivial_fields_AccountIdentitiesGroupedByAccessKeysCount(ds: DSLSchema):
    """ List all trivial fields of the AccountIdentitiesGroupedByAccessKeysCount type """
    return (
        ds.AccountIdentitiesGroupedByAccessKeysCount.singleAccessKeyCount,
        ds.AccountIdentitiesGroupedByAccessKeysCount.multipleAccessKeysCount,
    )
def list_trivial_fields_ActivitiesSummary(ds: DSLSchema):
    """ List all trivial fields of the ActivitiesSummary type """
    return (
    )
def list_trivial_fields_ActivitiesGroupedByPolicy(ds: DSLSchema):
    """ List all trivial fields of the ActivitiesGroupedByPolicy type """
    return (
        ds.ActivitiesGroupedByPolicy.policyId,
        ds.ActivitiesGroupedByPolicy.policyName,
        ds.ActivitiesGroupedByPolicy.count,
    )
def list_trivial_fields_ActivitiesGroupedByIdentity(ds: DSLSchema):
    """ List all trivial fields of the ActivitiesGroupedByIdentity type """
    return (
        ds.ActivitiesGroupedByIdentity.identityId,
        ds.ActivitiesGroupedByIdentity.identityName,
        ds.ActivitiesGroupedByIdentity.identityType,
        ds.ActivitiesGroupedByIdentity.count,
    )
def list_trivial_fields_AccountIdentityGroupedByMetadata(ds: DSLSchema):
    """ List all trivial fields of the AccountIdentityGroupedByMetadata type """
    return (
    )
def list_trivial_fields_ResourceRoleEligibilityData(ds: DSLSchema):
    """ List all trivial fields of the ResourceRoleEligibilityData type """
    return (
        ds.ResourceRoleEligibilityData.serviceType,
        ds.ResourceRoleEligibilityData.allResources,
        ds.ResourceRoleEligibilityData.index,
    )
def list_trivial_user_fields_ResourceRoleEligibilityData(ds: DSLSchema):
    """ List trivial fields of the ResourceRoleEligibilityData type accessible to USER role """
    return (
        ds.ResourceRoleEligibilityData.serviceType,
        ds.ResourceRoleEligibilityData.allResources,
        ds.ResourceRoleEligibilityData.index,
    )
def list_trivial_fields_RoleEligibilityData(ds: DSLSchema):
    """ List all trivial fields of the RoleEligibilityData type """
    return (
    )
def list_trivial_fields_GroupEligibilityData(ds: DSLSchema):
    """ List all trivial fields of the GroupEligibilityData type """
    return (
    )
def list_trivial_fields_AccessGroupPatternMatchData(ds: DSLSchema):
    """ List all trivial fields of the AccessGroupPatternMatchData type """
    return (
        ds.AccessGroupPatternMatchData.matchType,
        ds.AccessGroupPatternMatchData.pattern,
    )
def list_trivial_fields_ProviderEligibilityData(ds: DSLSchema):
    """ List all trivial fields of the ProviderEligibilityData type """
    return (
        ds.ProviderEligibilityData.providerId,
    )
def list_trivial_fields_ResourceSetEligibilityData(ds: DSLSchema):
    """ List all trivial fields of the ResourceSetEligibilityData type """
    return (
        ds.ResourceSetEligibilityData.name,
        ds.ResourceSetEligibilityData.eligibilityConstraint,
    )
def list_trivial_user_fields_ResourceSetEligibilityData(ds: DSLSchema):
    """ List trivial fields of the ResourceSetEligibilityData type accessible to USER role """
    return (
        ds.ResourceSetEligibilityData.name,
        ds.ResourceSetEligibilityData.eligibilityConstraint,
    )
def list_trivial_fields_ResourceRoleEligibilityConnection(ds: DSLSchema):
    """ List all trivial fields of the ResourceRoleEligibilityConnection type """
    return (
    )
def list_trivial_fields_ResourceRoleEligibilityEdge(ds: DSLSchema):
    """ List all trivial fields of the ResourceRoleEligibilityEdge type """
    return (
    )

# End of file: andromeda/nonpublic/graph/account_service.proto

# File: andromeda/nonpublic/graph/agent_registry.proto
def list_trivial_fields_AgentRegistryRecordLink(ds: DSLSchema):
    """ List all trivial fields of the AgentRegistryRecordLink type """
    return (
        ds.AgentRegistryRecordLink.id,
        ds.AgentRegistryRecordLink.role,
        ds.AgentRegistryRecordLink.origin,
        ds.AgentRegistryRecordLink.providerId,
        ds.AgentRegistryRecordLink.providerType,
        ds.AgentRegistryRecordLink.providerName,
        ds.AgentRegistryRecordLink.externalId,
        ds.AgentRegistryRecordLink.agentType,
        ds.AgentRegistryRecordLink.name,
        ds.AgentRegistryRecordLink.deviceId,
        ds.AgentRegistryRecordLink.deviceName,
        ds.AgentRegistryRecordLink.deviceUser,
        ds.AgentRegistryRecordLink.staleSince,
        ds.AgentRegistryRecordLink.governedIdSource,
        ds.AgentRegistryRecordLink.gatewayPrincipal,
        ds.AgentRegistryRecordLink.gatewayDiscriminator,
        ds.AgentRegistryRecordLink.deliveryState,
        ds.AgentRegistryRecordLink.deliveryChannel,
        ds.AgentRegistryRecordLink.deliveredAt,
        ds.AgentRegistryRecordLink.deliveryConfirmedAt,
        ds.AgentRegistryRecordLink.deliveryError,
        ds.AgentRegistryRecordLink.lastSeenAt,
        ds.AgentRegistryRecordLink.retiredAt,
        ds.AgentRegistryRecordLink.retiredBy,
    )
def list_trivial_fields_AgentRegistryRecord(ds: DSLSchema):
    """ List all trivial fields of the AgentRegistryRecord type """
    return (
        ds.AgentRegistryRecord.entryId,
        ds.AgentRegistryRecord.sponsorIdentityId,
        ds.AgentRegistryRecord.sponsorEmail,
        ds.AgentRegistryRecord.revokedAt,
        ds.AgentRegistryRecord.revokedBy,
        ds.AgentRegistryRecord.lastError,
        ds.AgentRegistryRecord.lastErrorAt,
        ds.AgentRegistryRecord.firstSeenAt,
        ds.AgentRegistryRecord.lastSeenAt,
    )

# End of file: andromeda/nonpublic/graph/agent_registry.proto

# File: andromeda/nonpublic/graph/access_management.proto
def list_trivial_fields_AccessManagement(ds: DSLSchema):
    """ List all trivial fields of the AccessManagement type """
    return (
    )
def list_trivial_fields_AccessRequestSummary(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestSummary type """
    return (
        ds.AccessRequestSummary.totalCount,
        ds.AccessRequestSummary.reviewRequiredCount,
        ds.AccessRequestSummary.approvedCount,
        ds.AccessRequestSummary.rejectedCount,
    )
def list_trivial_user_fields_AccessRequestSummary(ds: DSLSchema):
    """ List trivial fields of the AccessRequestSummary type accessible to USER role """
    return (
        ds.AccessRequestSummary.totalCount,
        ds.AccessRequestSummary.reviewRequiredCount,
        ds.AccessRequestSummary.approvedCount,
        ds.AccessRequestSummary.rejectedCount,
    )
def list_trivial_fields_AccessBundleEntitlementDataConnection(ds: DSLSchema):
    """ List all trivial fields of the AccessBundleEntitlementDataConnection type """
    return (
    )
def list_trivial_fields_AccessBundleEntitlementDataEdge(ds: DSLSchema):
    """ List all trivial fields of the AccessBundleEntitlementDataEdge type """
    return (
    )
def list_trivial_fields_AccessBundleEntitlementData(ds: DSLSchema):
    """ List all trivial fields of the AccessBundleEntitlementData type """
    return (
        ds.AccessBundleEntitlementData.providerId,
        ds.AccessBundleEntitlementData.index,
    )
def list_trivial_user_fields_AccessBundleEntitlementData(ds: DSLSchema):
    """ List trivial fields of the AccessBundleEntitlementData type accessible to USER role """
    return (
        ds.AccessBundleEntitlementData.providerId,
        ds.AccessBundleEntitlementData.index,
    )
def list_trivial_fields_ResourceSetData(ds: DSLSchema):
    """ List all trivial fields of the ResourceSetData type """
    return (
        ds.ResourceSetData.eligibilityConstraint,
    )
def list_trivial_user_fields_ResourceSetData(ds: DSLSchema):
    """ List trivial fields of the ResourceSetData type accessible to USER role """
    return (
        ds.ResourceSetData.eligibilityConstraint,
    )
def list_trivial_fields_AccessBundleData(ds: DSLSchema):
    """ List all trivial fields of the AccessBundleData type """
    return (
        ds.AccessBundleData.id,
        ds.AccessBundleData.name,
        ds.AccessBundleData.description,
        ds.AccessBundleData.ownerIds,
    )
def list_trivial_user_fields_AccessBundleData(ds: DSLSchema):
    """ List trivial fields of the AccessBundleData type accessible to USER role """
    return (
        ds.AccessBundleData.id,
        ds.AccessBundleData.name,
        ds.AccessBundleData.description,
        ds.AccessBundleData.ownerIds,
    )
def list_trivial_fields_AccessBundleEntitlementTypeSummary(ds: DSLSchema):
    """ List all trivial fields of the AccessBundleEntitlementTypeSummary type """
    return (
        ds.AccessBundleEntitlementTypeSummary.entitlementType,
        ds.AccessBundleEntitlementTypeSummary.count,
    )
def list_trivial_user_fields_AccessBundleEntitlementTypeSummary(ds: DSLSchema):
    """ List trivial fields of the AccessBundleEntitlementTypeSummary type accessible to USER role """
    return (
        ds.AccessBundleEntitlementTypeSummary.entitlementType,
        ds.AccessBundleEntitlementTypeSummary.count,
    )
def list_trivial_fields_AccessBundleEntitlementTypeSummaryConnection(ds: DSLSchema):
    """ List all trivial fields of the AccessBundleEntitlementTypeSummaryConnection type """
    return (
    )
def list_trivial_fields_AccessManagementEligibilityNode(ds: DSLSchema):
    """ List all trivial fields of the AccessManagementEligibilityNode type """
    return (
        ds.AccessManagementEligibilityNode.id,
        ds.AccessManagementEligibilityNode.name,
    )
def list_trivial_user_fields_AccessManagementEligibilityNode(ds: DSLSchema):
    """ List trivial fields of the AccessManagementEligibilityNode type accessible to USER role """
    return (
        ds.AccessManagementEligibilityNode.id,
        ds.AccessManagementEligibilityNode.name,
    )
def list_trivial_fields_AccessManagementEligibilityEdge(ds: DSLSchema):
    """ List all trivial fields of the AccessManagementEligibilityEdge type """
    return (
    )
def list_trivial_fields_AccessManagementEligibilityConnection(ds: DSLSchema):
    """ List all trivial fields of the AccessManagementEligibilityConnection type """
    return (
    )
def list_trivial_fields_AccessBundleEdge(ds: DSLSchema):
    """ List all trivial fields of the AccessBundleEdge type """
    return (
    )
def list_trivial_fields_AccessBundlesConnection(ds: DSLSchema):
    """ List all trivial fields of the AccessBundlesConnection type """
    return (
    )

# End of file: andromeda/nonpublic/graph/access_management.proto

# File: andromeda/nonpublic/graph/identity_service.proto
def list_trivial_fields_UnifiedIdentityPolicyDataEdge(ds: DSLSchema):
    """ List all trivial fields of the UnifiedIdentityPolicyDataEdge type """
    return (
    )
def list_trivial_fields_UnifiedIdentityPolicyDataConnection(ds: DSLSchema):
    """ List all trivial fields of the UnifiedIdentityPolicyDataConnection type """
    return (
    )
def list_trivial_fields_UnifiedIdentityPolicyData(ds: DSLSchema):
    """ List all trivial fields of the UnifiedIdentityPolicyData type """
    return (
        ds.UnifiedIdentityPolicyData.policyId,
        ds.UnifiedIdentityPolicyData.policyName,
        ds.UnifiedIdentityPolicyData.policyType,
        ds.UnifiedIdentityPolicyData.blastRisk,
        ds.UnifiedIdentityPolicyData.blastRiskLevel,
        ds.UnifiedIdentityPolicyData.isBlastRiskComputed,
        ds.UnifiedIdentityPolicyData.hasAdminPermissions,
        ds.UnifiedIdentityPolicyData.excessivePrivilegeScore,
        ds.UnifiedIdentityPolicyData.highRiskFrequentlyUsedPermissionsCount,
        ds.UnifiedIdentityPolicyData.highRiskInfrequentlyUsedPermissionsCount,
        ds.UnifiedIdentityPolicyData.highRiskUnusedPermissionsCount,
        ds.UnifiedIdentityPolicyData.lowRiskFrequentlyUsedPermissionsCount,
        ds.UnifiedIdentityPolicyData.lowRiskInfrequentlyUsedPermissionsCount,
        ds.UnifiedIdentityPolicyData.lowRiskUnusedPermissionsCount,
        ds.UnifiedIdentityPolicyData.unusedPermissionsPercentage,
        ds.UnifiedIdentityPolicyData.untrackedPermissionsCount,
        ds.UnifiedIdentityPolicyData.accountId,
        ds.UnifiedIdentityPolicyData.accountName,
        ds.UnifiedIdentityPolicyData.accountMode,
        ds.UnifiedIdentityPolicyData.roleTrustDocument,
    )
def list_trivial_fields_RiskFactorData(ds: DSLSchema):
    """ List all trivial fields of the RiskFactorData type """
    return (
        ds.RiskFactorData.type,
        ds.RiskFactorData.category,
    )
def list_trivial_user_fields_RiskFactorData(ds: DSLSchema):
    """ List trivial fields of the RiskFactorData type accessible to USER role """
    return (
        ds.RiskFactorData.type,
        ds.RiskFactorData.category,
    )
def list_trivial_fields_RiskFactors(ds: DSLSchema):
    """ List all trivial fields of the RiskFactors type """
    return (
        ds.RiskFactors.noMfa,
        ds.RiskFactors.weakMfa,
        ds.RiskFactors.stale,
        ds.RiskFactors.unusualTravel,
        ds.RiskFactors.anomalousCloudActivity,
        ds.RiskFactors.anomalousAppActivity,
        ds.RiskFactors.anomalousLoginActivity,
        ds.RiskFactors.highBlastRisk,
        ds.RiskFactors.passwordHygiene,
        ds.RiskFactors.keyHygiene,
        ds.RiskFactors.accessKeyRotationPastDueDate,
        ds.RiskFactors.highExternalRisk,
    )
def list_trivial_fields_AccessKeySignificanceData(ds: DSLSchema):
    """ List all trivial fields of the AccessKeySignificanceData type """
    return (
        ds.AccessKeySignificanceData.accessKeyInactive365DaysPlus,
        ds.AccessKeySignificanceData.accessKeyInactive180365Days,
        ds.AccessKeySignificanceData.accessKeyInactive90180Days,
        ds.AccessKeySignificanceData.accessKeyInactive3090Days,
        ds.AccessKeySignificanceData.accessKeyActive,
    )
def list_trivial_fields_AccessData(ds: DSLSchema):
    """ List all trivial fields of the AccessData type """
    return (
    )
def list_trivial_fields_ConsoleAccessData(ds: DSLSchema):
    """ List all trivial fields of the ConsoleAccessData type """
    return (
        ds.ConsoleAccessData.lastUsed,
    )
def list_trivial_fields_ConsoleOpsInsight(ds: DSLSchema):
    """ List all trivial fields of the ConsoleOpsInsight type """
    return (
        ds.ConsoleOpsInsight.type,
        ds.ConsoleOpsInsight.category,
    )
def list_trivial_fields_IdentityOpsInsightData(ds: DSLSchema):
    """ List all trivial fields of the IdentityOpsInsightData type """
    return (
        ds.IdentityOpsInsightData.type,
        ds.IdentityOpsInsightData.category,
        ds.IdentityOpsInsightData.isAccepted,
    )
def list_trivial_user_fields_IdentityOpsInsightData(ds: DSLSchema):
    """ List trivial fields of the IdentityOpsInsightData type accessible to USER role """
    return (
        ds.IdentityOpsInsightData.type,
        ds.IdentityOpsInsightData.category,
    )
def list_trivial_fields_ProviderIdentityOpsInsightData(ds: DSLSchema):
    """ List all trivial fields of the ProviderIdentityOpsInsightData type """
    return (
        ds.ProviderIdentityOpsInsightData.type,
        ds.ProviderIdentityOpsInsightData.category,
        ds.ProviderIdentityOpsInsightData.isAccepted,
    )
def list_trivial_user_fields_ProviderIdentityOpsInsightData(ds: DSLSchema):
    """ List trivial fields of the ProviderIdentityOpsInsightData type accessible to USER role """
    return (
        ds.ProviderIdentityOpsInsightData.type,
        ds.ProviderIdentityOpsInsightData.category,
    )
def list_trivial_fields_IdentitySignificanceData(ds: DSLSchema):
    """ List all trivial fields of the IdentitySignificanceData type """
    return (
        ds.IdentitySignificanceData.isSuperAdmin,
        ds.IdentitySignificanceData.isAccountOwner,
        ds.IdentitySignificanceData.isAccountAdmin,
        ds.IdentitySignificanceData.isRiskAccepted,
        ds.IdentitySignificanceData.isInactive,
        ds.IdentitySignificanceData.isNonCompliant,
        ds.IdentitySignificanceData.isDataInconsistent,
        ds.IdentitySignificanceData.hasCrossAccountWithCriticalityEscalation,
        ds.IdentitySignificanceData.isDeactivatedUserWithPolicyBindings,
        ds.IdentitySignificanceData.isLocalIdentity,
        ds.IdentitySignificanceData.isInactive3090Days,
        ds.IdentitySignificanceData.isInactive90180Days,
        ds.IdentitySignificanceData.isInactive180365Days,
        ds.IdentitySignificanceData.isInactive365DaysPlus,
    )
def list_trivial_fields_Activity(ds: DSLSchema):
    """ List all trivial fields of the Activity type """
    return (
        ds.Activity.providerId,
        ds.Activity.providerName,
        ds.Activity.providerType,
        ds.Activity.providerLogoUrl,
        ds.Activity.providerCategory,
        ds.Activity.accountName,
        ds.Activity.accountId,
        ds.Activity.scopeId,
        ds.Activity.scopeType,
        ds.Activity.timestamp,
        ds.Activity.action,
        ds.Activity.identityIncarnationId,
        ds.Activity.policyId,
        ds.Activity.policyName,
        ds.Activity.accessType,
        ds.Activity.userId,
        ds.Activity.identityId,
        ds.Activity.identityName,
        ds.Activity.identityType,
    )
def list_trivial_user_fields_Activity(ds: DSLSchema):
    """ List trivial fields of the Activity type accessible to USER role """
    return (
        ds.Activity.providerId,
        ds.Activity.providerName,
        ds.Activity.providerType,
        ds.Activity.providerLogoUrl,
        ds.Activity.providerCategory,
        ds.Activity.accountName,
        ds.Activity.scopeId,
        ds.Activity.scopeType,
        ds.Activity.timestamp,
        ds.Activity.action,
        ds.Activity.policyId,
        ds.Activity.policyName,
        ds.Activity.identityId,
        ds.Activity.identityName,
        ds.Activity.identityType,
    )
def list_trivial_fields_ActivityError(ds: DSLSchema):
    """ List all trivial fields of the ActivityError type """
    return (
        ds.ActivityError.errorCode,
        ds.ActivityError.errorString,
    )
def list_trivial_user_fields_ActivityError(ds: DSLSchema):
    """ List trivial fields of the ActivityError type accessible to USER role """
    return (
        ds.ActivityError.errorCode,
        ds.ActivityError.errorString,
    )
def list_trivial_fields_KnownLocation(ds: DSLSchema):
    """ List all trivial fields of the KnownLocation type """
    return (
        ds.KnownLocation.timestamp,
    )
def list_trivial_user_fields_KnownLocation(ds: DSLSchema):
    """ List trivial fields of the KnownLocation type accessible to USER role """
    return (
        ds.KnownLocation.timestamp,
    )
def list_trivial_fields_Device(ds: DSLSchema):
    """ List all trivial fields of the Device type """
    return (
        ds.Device.deviceInfo,
        ds.Device.ipAddress,
        ds.Device.os,
        ds.Device.engine,
        ds.Device.architecture,
    )
def list_trivial_user_fields_Device(ds: DSLSchema):
    """ List trivial fields of the Device type accessible to USER role """
    return (
        ds.Device.deviceInfo,
        ds.Device.ipAddress,
    )
def list_trivial_fields_KnownDevice(ds: DSLSchema):
    """ List all trivial fields of the KnownDevice type """
    return (
        ds.KnownDevice.timestamp,
    )
def list_trivial_user_fields_KnownDevice(ds: DSLSchema):
    """ List trivial fields of the KnownDevice type accessible to USER role """
    return (
        ds.KnownDevice.timestamp,
    )
def list_trivial_fields_ActivitiesConnection(ds: DSLSchema):
    """ List all trivial fields of the ActivitiesConnection type """
    return (
    )
def list_trivial_fields_AgenticActivitiesConnection(ds: DSLSchema):
    """ List all trivial fields of the AgenticActivitiesConnection type """
    return (
    )
def list_trivial_fields_AgenticActivityEdge(ds: DSLSchema):
    """ List all trivial fields of the AgenticActivityEdge type """
    return (
    )
def list_trivial_fields_AgenticActivity(ds: DSLSchema):
    """ List all trivial fields of the AgenticActivity type """
    return (
        ds.AgenticActivity.timestamp,
        ds.AgenticActivity.actingIdentity,
        ds.AgenticActivity.actingIdentityId,
        ds.AgenticActivity.actorName,
        ds.AgenticActivity.actorId,
        ds.AgenticActivity.userAgent,
        ds.AgenticActivity.action,
        ds.AgenticActivity.resource,
        ds.AgenticActivity.providerId,
        ds.AgenticActivity.providerName,
        ds.AgenticActivity.providerType,
        ds.AgenticActivity.scopeId,
        ds.AgenticActivity.scopeType,
        ds.AgenticActivity.scopeName,
        ds.AgenticActivity.agentId,
        ds.AgenticActivity.agentName,
        ds.AgenticActivity.sourceIp,
        ds.AgenticActivity.agentExternalId,
        ds.AgenticActivity.viaGateway,
    )
def list_trivial_user_fields_AgenticActivity(ds: DSLSchema):
    """ List trivial fields of the AgenticActivity type accessible to USER role """
    return (
        ds.AgenticActivity.timestamp,
        ds.AgenticActivity.actingIdentity,
        ds.AgenticActivity.actingIdentityId,
        ds.AgenticActivity.actorName,
        ds.AgenticActivity.actorId,
        ds.AgenticActivity.userAgent,
        ds.AgenticActivity.action,
        ds.AgenticActivity.resource,
        ds.AgenticActivity.providerId,
        ds.AgenticActivity.providerName,
        ds.AgenticActivity.providerType,
        ds.AgenticActivity.scopeId,
        ds.AgenticActivity.scopeType,
        ds.AgenticActivity.scopeName,
        ds.AgenticActivity.agentId,
        ds.AgenticActivity.agentName,
        ds.AgenticActivity.sourceIp,
        ds.AgenticActivity.agentExternalId,
        ds.AgenticActivity.viaGateway,
    )
def list_trivial_fields_KnownLocationsConnection(ds: DSLSchema):
    """ List all trivial fields of the KnownLocationsConnection type """
    return (
    )
def list_trivial_fields_IdentityLocationsConnection(ds: DSLSchema):
    """ List all trivial fields of the IdentityLocationsConnection type """
    return (
    )
def list_trivial_fields_IdentityLocationEdge(ds: DSLSchema):
    """ List all trivial fields of the IdentityLocationEdge type """
    return (
    )
def list_trivial_fields_IdentityLocationNode(ds: DSLSchema):
    """ List all trivial fields of the IdentityLocationNode type """
    return (
        ds.IdentityLocationNode.city,
        ds.IdentityLocationNode.country,
        ds.IdentityLocationNode.locationStatus,
        ds.IdentityLocationNode.firstSeen,
        ds.IdentityLocationNode.lastSeen,
        ds.IdentityLocationNode.daysUsed,
        ds.IdentityLocationNode.latitude,
        ds.IdentityLocationNode.longitude,
    )
def list_trivial_user_fields_IdentityLocationNode(ds: DSLSchema):
    """ List trivial fields of the IdentityLocationNode type accessible to USER role """
    return (
        ds.IdentityLocationNode.city,
        ds.IdentityLocationNode.country,
        ds.IdentityLocationNode.lastSeen,
    )
def list_trivial_fields_KnownDevicesConnection(ds: DSLSchema):
    """ List all trivial fields of the KnownDevicesConnection type """
    return (
    )
def list_trivial_fields_IdentityProviderDataEdge(ds: DSLSchema):
    """ List all trivial fields of the IdentityProviderDataEdge type """
    return (
    )
def list_trivial_fields_IdentityProvidersDataConnection(ds: DSLSchema):
    """ List all trivial fields of the IdentityProvidersDataConnection type """
    return (
    )
def list_trivial_fields_IdentityProviderData(ds: DSLSchema):
    """ List all trivial fields of the IdentityProviderData type """
    return (
        ds.IdentityProviderData.providerId,
        ds.IdentityProviderData.providerName,
        ds.IdentityProviderData.type,
        ds.IdentityProviderData.providerCategory,
        ds.IdentityProviderData.providerTierId,
        ds.IdentityProviderData.providerTierName,
        ds.IdentityProviderData.isOwner,
        ds.IdentityProviderData.accountsCount,
        ds.IdentityProviderData.applicationAuthType,
        ds.IdentityProviderData.blastRisk,
        ds.IdentityProviderData.isBlastRiskComputed,
        ds.IdentityProviderData.isSuperAdmin,
        ds.IdentityProviderData.serviceIdentitiesCount,
        ds.IdentityProviderData.accessRequestsCount,
        ds.IdentityProviderData.authType,
        ds.IdentityProviderData.providerState,
        ds.IdentityProviderData.activityCount,
        ds.IdentityProviderData.lastActivityAt,
        ds.IdentityProviderData.userResolvedAssignmentsCount,
        ds.IdentityProviderData.accessTypes,
        ds.IdentityProviderData.isUnrestrictedApp,
        ds.IdentityProviderData.adDomain,
        ds.IdentityProviderData.organizationalUnit,
    )
def list_trivial_user_fields_IdentityProviderData(ds: DSLSchema):
    """ List trivial fields of the IdentityProviderData type accessible to USER role """
    return (
        ds.IdentityProviderData.providerId,
        ds.IdentityProviderData.providerName,
        ds.IdentityProviderData.type,
        ds.IdentityProviderData.providerCategory,
        ds.IdentityProviderData.blastRisk,
        ds.IdentityProviderData.userResolvedAssignmentsCount,
    )
def list_trivial_fields_IdentityProviderMembersMetadata(ds: DSLSchema):
    """ List all trivial fields of the IdentityProviderMembersMetadata type """
    return (
        ds.IdentityProviderMembersMetadata.successfulLoginsByUsersCount,
        ds.IdentityProviderMembersMetadata.successfulLoginsCount,
        ds.IdentityProviderMembersMetadata.failedLoginsByUsersCount,
        ds.IdentityProviderMembersMetadata.failedLoginsCount,
        ds.IdentityProviderMembersMetadata.loginsCount,
        ds.IdentityProviderMembersMetadata.loginsByUsersCount,
    )
def list_trivial_fields_IdentityDataIssue(ds: DSLSchema):
    """ List all trivial fields of the IdentityDataIssue type """
    return (
        ds.IdentityDataIssue.type,
        ds.IdentityDataIssue.description,
    )
def list_trivial_fields_IdentityDataIssueEdge(ds: DSLSchema):
    """ List all trivial fields of the IdentityDataIssueEdge type """
    return (
    )
def list_trivial_fields_IdentityDataIssueConnection(ds: DSLSchema):
    """ List all trivial fields of the IdentityDataIssueConnection type """
    return (
    )
def list_trivial_fields_IdentityInsight(ds: DSLSchema):
    """ List all trivial fields of the IdentityInsight type """
    return (
        ds.IdentityInsight.summary,
    )
def list_trivial_fields_IdentityInsightLocation(ds: DSLSchema):
    """ List all trivial fields of the IdentityInsightLocation type """
    return (
        ds.IdentityInsightLocation.city,
        ds.IdentityInsightLocation.locationState,
        ds.IdentityInsightLocation.country,
        ds.IdentityInsightLocation.countryCode,
        ds.IdentityInsightLocation.zipCode,
        ds.IdentityInsightLocation.streetAddress,
    )
def list_trivial_user_fields_IdentityInsightLocation(ds: DSLSchema):
    """ List trivial fields of the IdentityInsightLocation type accessible to USER role """
    return (
        ds.IdentityInsightLocation.city,
        ds.IdentityInsightLocation.locationState,
        ds.IdentityInsightLocation.country,
    )
def list_trivial_fields_IdentityHrisData(ds: DSLSchema):
    """ List all trivial fields of the IdentityHrisData type """
    return (
        ds.IdentityHrisData.id,
        ds.IdentityHrisData.name,
        ds.IdentityHrisData.email,
        ds.IdentityHrisData.title,
        ds.IdentityHrisData.positionTitle,
        ds.IdentityHrisData.businessTitle,
        ds.IdentityHrisData.department,
        ds.IdentityHrisData.orgName,
        ds.IdentityHrisData.managerId,
        ds.IdentityHrisData.managerName,
        ds.IdentityHrisData.managerEmail,
        ds.IdentityHrisData.managerTitle,
        ds.IdentityHrisData.hrType,
        ds.IdentityHrisData.hireDate,
        ds.IdentityHrisData.terminationDate,
        ds.IdentityHrisData.category,
        ds.IdentityHrisData.state,
        ds.IdentityHrisData.username,
    )
def list_trivial_user_fields_IdentityHrisData(ds: DSLSchema):
    """ List trivial fields of the IdentityHrisData type accessible to USER role """
    return (
        ds.IdentityHrisData.id,
        ds.IdentityHrisData.name,
        ds.IdentityHrisData.email,
        ds.IdentityHrisData.title,
        ds.IdentityHrisData.department,
        ds.IdentityHrisData.managerId,
        ds.IdentityHrisData.managerName,
        ds.IdentityHrisData.managerEmail,
        ds.IdentityHrisData.managerTitle,
        ds.IdentityHrisData.hrType,
        ds.IdentityHrisData.state,
    )
def list_trivial_fields_IdentityIdpData(ds: DSLSchema):
    """ List all trivial fields of the IdentityIdpData type """
    return (
        ds.IdentityIdpData.id,
        ds.IdentityIdpData.username,
        ds.IdentityIdpData.name,
        ds.IdentityIdpData.email,
        ds.IdentityIdpData.mfaEnabled,
        ds.IdentityIdpData.title,
        ds.IdentityIdpData.managerId,
        ds.IdentityIdpData.managerName,
        ds.IdentityIdpData.managerEmail,
        ds.IdentityIdpData.managerUsername,
        ds.IdentityIdpData.managerTitle,
        ds.IdentityIdpData.department,
        ds.IdentityIdpData.hrType,
        ds.IdentityIdpData.state,
        ds.IdentityIdpData.isPrivilegedUser,
    )
def list_trivial_user_fields_IdentityIdpData(ds: DSLSchema):
    """ List trivial fields of the IdentityIdpData type accessible to USER role """
    return (
        ds.IdentityIdpData.id,
        ds.IdentityIdpData.email,
    )
def list_trivial_fields_IdpApplication(ds: DSLSchema):
    """ List all trivial fields of the IdpApplication type """
    return (
        ds.IdpApplication.applicationOriginId,
        ds.IdpApplication.applicationName,
    )
def list_trivial_fields_AwsExternalId(ds: DSLSchema):
    """ List all trivial fields of the AwsExternalId type """
    return (
        ds.AwsExternalId.id,
        ds.AwsExternalId.issuer,
    )
def list_trivial_fields_IdentityProviderIdpSsoData(ds: DSLSchema):
    """ List all trivial fields of the IdentityProviderIdpSsoData type """
    return (
        ds.IdentityProviderIdpSsoData.username,
        ds.IdentityProviderIdpSsoData.idpProviderId,
        ds.IdentityProviderIdpSsoData.idpProviderName,
        ds.IdentityProviderIdpSsoData.state,
    )
def list_trivial_user_fields_IdentityProviderIdpSsoData(ds: DSLSchema):
    """ List trivial fields of the IdentityProviderIdpSsoData type accessible to USER role """
    return (
        ds.IdentityProviderIdpSsoData.idpProviderId,
        ds.IdentityProviderIdpSsoData.idpProviderName,
    )
def list_trivial_fields_IdentityAwsIdcData(ds: DSLSchema):
    """ List all trivial fields of the IdentityAwsIdcData type """
    return (
        ds.IdentityAwsIdcData.username,
        ds.IdentityAwsIdcData.name,
        ds.IdentityAwsIdcData.id,
        ds.IdentityAwsIdcData.email,
        ds.IdentityAwsIdcData.title,
        ds.IdentityAwsIdcData.scimType,
        ds.IdentityAwsIdcData.userType,
        ds.IdentityAwsIdcData.state,
    )
def list_trivial_user_fields_IdentityAwsIdcData(ds: DSLSchema):
    """ List trivial fields of the IdentityAwsIdcData type accessible to USER role """
    return (
        ds.IdentityAwsIdcData.username,
        ds.IdentityAwsIdcData.name,
        ds.IdentityAwsIdcData.id,
        ds.IdentityAwsIdcData.email,
        ds.IdentityAwsIdcData.title,
        ds.IdentityAwsIdcData.scimType,
        ds.IdentityAwsIdcData.state,
    )
def list_trivial_fields_IdentityAzureData(ds: DSLSchema):
    """ List all trivial fields of the IdentityAzureData type """
    return (
        ds.IdentityAzureData.username,
        ds.IdentityAzureData.name,
        ds.IdentityAzureData.id,
        ds.IdentityAzureData.azureObjectId,
        ds.IdentityAzureData.email,
        ds.IdentityAzureData.title,
        ds.IdentityAzureData.state,
    )
def list_trivial_user_fields_IdentityAzureData(ds: DSLSchema):
    """ List trivial fields of the IdentityAzureData type accessible to USER role """
    return (
        ds.IdentityAzureData.email,
    )
def list_trivial_fields_IdentityApplicationData(ds: DSLSchema):
    """ List all trivial fields of the IdentityApplicationData type """
    return (
        ds.IdentityApplicationData.username,
        ds.IdentityApplicationData.name,
        ds.IdentityApplicationData.id,
        ds.IdentityApplicationData.applicationObjectId,
        ds.IdentityApplicationData.email,
        ds.IdentityApplicationData.state,
        ds.IdentityApplicationData.applicationType,
    )
def list_trivial_fields_OrganizationInfo(ds: DSLSchema):
    """ List all trivial fields of the OrganizationInfo type """
    return (
        ds.OrganizationInfo.employeeId,
        ds.OrganizationInfo.orgName,
        ds.OrganizationInfo.businessTitle,
        ds.OrganizationInfo.managerId,
        ds.OrganizationInfo.managerName,
        ds.OrganizationInfo.positionTitle,
        ds.OrganizationInfo.department,
        ds.OrganizationInfo.city,
        ds.OrganizationInfo.country,
        ds.OrganizationInfo.hrType,
    )
def list_trivial_fields_IdentityAwsIamData(ds: DSLSchema):
    """ List all trivial fields of the IdentityAwsIamData type """
    return (
        ds.IdentityAwsIamData.id,
        ds.IdentityAwsIamData.username,
        ds.IdentityAwsIamData.arn,
        ds.IdentityAwsIamData.path,
        ds.IdentityAwsIamData.originProviderId,
        ds.IdentityAwsIamData.originProviderName,
        ds.IdentityAwsIamData.consoleAccess,
        ds.IdentityAwsIamData.state,
        ds.IdentityAwsIamData.name,
    )
def list_trivial_user_fields_IdentityAwsIamData(ds: DSLSchema):
    """ List trivial fields of the IdentityAwsIamData type accessible to USER role """
    return (
        ds.IdentityAwsIamData.id,
        ds.IdentityAwsIamData.username,
        ds.IdentityAwsIamData.arn,
        ds.IdentityAwsIamData.path,
        ds.IdentityAwsIamData.originProviderName,
        ds.IdentityAwsIamData.consoleAccess,
        ds.IdentityAwsIamData.state,
        ds.IdentityAwsIamData.name,
    )
def list_trivial_fields_AccessKeyData(ds: DSLSchema):
    """ List all trivial fields of the AccessKeyData type """
    return (
        ds.AccessKeyData.id,
        ds.AccessKeyData.keyId,
        ds.AccessKeyData.name,
        ds.AccessKeyData.createdAt,
        ds.AccessKeyData.lastUsed,
        ds.AccessKeyData.keyRotationPastDueDays,
        ds.AccessKeyData.status,
        ds.AccessKeyData.keyRotationDueAt,
        ds.AccessKeyData.expiresAt,
        ds.AccessKeyData.hasExpiry,
        ds.AccessKeyData.isMarkedForDecommissioning,
        ds.AccessKeyData.markedForDecommissioningAt,
        ds.AccessKeyData.deactivatedAt,
        ds.AccessKeyData.identityOriginType,
        ds.AccessKeyData.keyType,
        ds.AccessKeyData.expirySupported,
    )
def list_trivial_user_fields_AccessKeyData(ds: DSLSchema):
    """ List trivial fields of the AccessKeyData type accessible to USER role """
    return (
        ds.AccessKeyData.keyId,
        ds.AccessKeyData.createdAt,
        ds.AccessKeyData.lastUsed,
        ds.AccessKeyData.keyRotationPastDueDays,
        ds.AccessKeyData.status,
        ds.AccessKeyData.keyRotationDueAt,
        ds.AccessKeyData.expiresAt,
        ds.AccessKeyData.hasExpiry,
        ds.AccessKeyData.isMarkedForDecommissioning,
        ds.AccessKeyData.markedForDecommissioningAt,
        ds.AccessKeyData.deactivatedAt,
        ds.AccessKeyData.expirySupported,
    )
def list_trivial_fields_KeyRiskData(ds: DSLSchema):
    """ List all trivial fields of the KeyRiskData type """
    return (
        ds.KeyRiskData.type,
        ds.KeyRiskData.category,
    )
def list_trivial_fields_KeyOpsInsightData(ds: DSLSchema):
    """ List all trivial fields of the KeyOpsInsightData type """
    return (
        ds.KeyOpsInsightData.type,
        ds.KeyOpsInsightData.category,
    )
def list_trivial_user_fields_KeyOpsInsightData(ds: DSLSchema):
    """ List trivial fields of the KeyOpsInsightData type accessible to USER role """
    return (
        ds.KeyOpsInsightData.type,
    )
def list_trivial_fields_MfaData(ds: DSLSchema):
    """ List all trivial fields of the MfaData type """
    return (
        ds.MfaData.mfaFactorId,
        ds.MfaData.factorType,
        ds.MfaData.mfaCreatedAt,
        ds.MfaData.mfaStrength,
    )
def list_trivial_user_fields_MfaData(ds: DSLSchema):
    """ List trivial fields of the MfaData type accessible to USER role """
    return (
        ds.MfaData.mfaFactorId,
        ds.MfaData.factorType,
        ds.MfaData.mfaCreatedAt,
        ds.MfaData.mfaStrength,
    )
def list_trivial_fields_IdentityOrgInfo(ds: DSLSchema):
    """ List all trivial fields of the IdentityOrgInfo type """
    return (
        ds.IdentityOrgInfo.hrType,
        ds.IdentityOrgInfo.hireDate,
        ds.IdentityOrgInfo.terminationDate,
        ds.IdentityOrgInfo.orgName,
        ds.IdentityOrgInfo.managerName,
        ds.IdentityOrgInfo.managerId,
        ds.IdentityOrgInfo.department,
        ds.IdentityOrgInfo.title,
        ds.IdentityOrgInfo.managerUuid,
        ds.IdentityOrgInfo.positionTitle,
        ds.IdentityOrgInfo.businessTitle,
    )
def list_trivial_user_fields_IdentityOrgInfo(ds: DSLSchema):
    """ List trivial fields of the IdentityOrgInfo type accessible to USER role """
    return (
        ds.IdentityOrgInfo.hrType,
        ds.IdentityOrgInfo.orgName,
        ds.IdentityOrgInfo.managerName,
        ds.IdentityOrgInfo.managerId,
        ds.IdentityOrgInfo.department,
        ds.IdentityOrgInfo.title,
        ds.IdentityOrgInfo.positionTitle,
        ds.IdentityOrgInfo.businessTitle,
    )
def list_trivial_fields_UserGroupMembershipConnection(ds: DSLSchema):
    """ List all trivial fields of the UserGroupMembershipConnection type """
    return (
    )
def list_trivial_fields_UserGroupMembershipEdge(ds: DSLSchema):
    """ List all trivial fields of the UserGroupMembershipEdge type """
    return (
        ds.UserGroupMembershipEdge.bindingType,
        ds.UserGroupMembershipEdge.isAndromedaManaged,
    )
def list_trivial_user_fields_UserGroupMembershipEdge(ds: DSLSchema):
    """ List trivial fields of the UserGroupMembershipEdge type accessible to USER role """
    return (
        ds.UserGroupMembershipEdge.bindingType,
        ds.UserGroupMembershipEdge.isAndromedaManaged,
    )
def list_trivial_fields_IdentityOriginData(ds: DSLSchema):
    """ List all trivial fields of the IdentityOriginData type """
    return (
        ds.IdentityOriginData.identityOriginType,
        ds.IdentityOriginData.originId,
        ds.IdentityOriginData.originName,
        ds.IdentityOriginData.isSourceOfTruth,
        ds.IdentityOriginData.hasIncarnation,
        ds.IdentityOriginData.originUserId,
        ds.IdentityOriginData.originUserName,
        ds.IdentityOriginData.originUserUsername,
        ds.IdentityOriginData.userCreatedAt,
        ds.IdentityOriginData.lastUpdatedAt,
        ds.IdentityOriginData.lastLoginAt,
        ds.IdentityOriginData.passwordLastUsed,
        ds.IdentityOriginData.passwordLastChangedAt,
        ds.IdentityOriginData.deprovisionedAt,
        ds.IdentityOriginData.state,
        ds.IdentityOriginData.blastRisk,
        ds.IdentityOriginData.blastRiskLevel,
        ds.IdentityOriginData.providerId,
        ds.IdentityOriginData.providerName,
        ds.IdentityOriginData.originUserExternalId,
        ds.IdentityOriginData.originUserEmail,
        ds.IdentityOriginData.isIncarnation,
        ds.IdentityOriginData.isPrivilegedUser,
        ds.IdentityOriginData.consoleAccess,
    )
def list_trivial_user_fields_IdentityOriginData(ds: DSLSchema):
    """ List trivial fields of the IdentityOriginData type accessible to USER role """
    return (
        ds.IdentityOriginData.identityOriginType,
        ds.IdentityOriginData.originId,
        ds.IdentityOriginData.originName,
        ds.IdentityOriginData.isSourceOfTruth,
        ds.IdentityOriginData.originUserId,
        ds.IdentityOriginData.originUserName,
        ds.IdentityOriginData.originUserUsername,
        ds.IdentityOriginData.passwordLastChangedAt,
        ds.IdentityOriginData.deprovisionedAt,
        ds.IdentityOriginData.state,
        ds.IdentityOriginData.blastRisk,
        ds.IdentityOriginData.providerId,
        ds.IdentityOriginData.originUserExternalId,
        ds.IdentityOriginData.originUserEmail,
    )
def list_trivial_fields_IdentityOriginDataEdge(ds: DSLSchema):
    """ List all trivial fields of the IdentityOriginDataEdge type """
    return (
    )
def list_trivial_fields_IdentityOriginDataConnection(ds: DSLSchema):
    """ List all trivial fields of the IdentityOriginDataConnection type """
    return (
    )
def list_trivial_fields_ProviderOwnershipSummary(ds: DSLSchema):
    """ List all trivial fields of the ProviderOwnershipSummary type """
    return (
        ds.ProviderOwnershipSummary.id,
        ds.ProviderOwnershipSummary.name,
        ds.ProviderOwnershipSummary.type,
    )
def list_trivial_user_fields_ProviderOwnershipSummary(ds: DSLSchema):
    """ List trivial fields of the ProviderOwnershipSummary type accessible to USER role """
    return (
        ds.ProviderOwnershipSummary.id,
        ds.ProviderOwnershipSummary.name,
        ds.ProviderOwnershipSummary.type,
    )
def list_trivial_fields_IdentityProvidersSummary(ds: DSLSchema):
    """ List all trivial fields of the IdentityProvidersSummary type """
    return (
    )
def list_trivial_fields_AccountOwnershipSummary(ds: DSLSchema):
    """ List all trivial fields of the AccountOwnershipSummary type """
    return (
        ds.AccountOwnershipSummary.accountId,
        ds.AccountOwnershipSummary.accountName,
        ds.AccountOwnershipSummary.providerId,
        ds.AccountOwnershipSummary.providerName,
        ds.AccountOwnershipSummary.providerType,
    )
def list_trivial_user_fields_AccountOwnershipSummary(ds: DSLSchema):
    """ List trivial fields of the AccountOwnershipSummary type accessible to USER role """
    return (
        ds.AccountOwnershipSummary.accountId,
        ds.AccountOwnershipSummary.accountName,
        ds.AccountOwnershipSummary.providerId,
        ds.AccountOwnershipSummary.providerName,
        ds.AccountOwnershipSummary.providerType,
    )
def list_trivial_fields_IdentityAccountSummary(ds: DSLSchema):
    """ List all trivial fields of the IdentityAccountSummary type """
    return (
    )
def list_trivial_fields_IdentityAccountsDataConnection(ds: DSLSchema):
    """ List all trivial fields of the IdentityAccountsDataConnection type """
    return (
    )
def list_trivial_fields_IdentityAccountDataEdge(ds: DSLSchema):
    """ List all trivial fields of the IdentityAccountDataEdge type """
    return (
    )
def list_trivial_fields_IdentityGroupData(ds: DSLSchema):
    """ List all trivial fields of the IdentityGroupData type """
    return (
        ds.IdentityGroupData.id,
        ds.IdentityGroupData.name,
        ds.IdentityGroupData.type,
        ds.IdentityGroupData.lastUpdatedAt,
        ds.IdentityGroupData.groupCreatedAt,
        ds.IdentityGroupData.membershipModifiedAt,
    )
def list_trivial_fields_IdentityGroupDataEdge(ds: DSLSchema):
    """ List all trivial fields of the IdentityGroupDataEdge type """
    return (
    )
def list_trivial_fields_IdentityGroupsDataConnection(ds: DSLSchema):
    """ List all trivial fields of the IdentityGroupsDataConnection type """
    return (
    )
def list_trivial_fields_Group(ds: DSLSchema):
    """ List all trivial fields of the Group type """
    return (
        ds.Group.id,
        ds.Group.name,
        ds.Group.externalId,
        ds.Group.type,
        ds.Group.groupType,
        ds.Group.lastUpdatedAt,
        ds.Group.groupCreatedAt,
        ds.Group.groupDescription,
        ds.Group.groupEmail,
        ds.Group.updatedAt,
        ds.Group.originCreatedAt,
        ds.Group.originUpdatedAt,
        ds.Group.alternateName,
        ds.Group.membershipRule,
        ds.Group.adDomain,
        ds.Group.organizationalUnit,
        ds.Group.resolvedMembersCount,
    )
def list_trivial_user_fields_Group(ds: DSLSchema):
    """ List trivial fields of the Group type accessible to USER role """
    return (
        ds.Group.id,
        ds.Group.name,
        ds.Group.externalId,
        ds.Group.type,
        ds.Group.groupType,
        ds.Group.groupDescription,
        ds.Group.alternateName,
        ds.Group.membershipRule,
        ds.Group.adDomain,
        ds.Group.organizationalUnit,
        ds.Group.resolvedMembersCount,
    )
def list_trivial_fields_GroupCacheData(ds: DSLSchema):
    """ List all trivial fields of the GroupCacheData type """
    return (
        ds.GroupCacheData.syncType,
        ds.GroupCacheData.hasHumanIdentities,
        ds.GroupCacheData.hasNonHumanIdentities,
        ds.GroupCacheData.humanIdentitiesCount,
        ds.GroupCacheData.nonHumanIdentitiesCount,
        ds.GroupCacheData.groupMembersCount,
        ds.GroupCacheData.isLocalGroup,
    )
def list_trivial_fields_GroupHierarchySummary(ds: DSLSchema):
    """ List all trivial fields of the GroupHierarchySummary type """
    return (
        ds.GroupHierarchySummary.totalParentGroupsCount,
        ds.GroupHierarchySummary.directParentGroupsCount,
        ds.GroupHierarchySummary.childGroupsCount,
        ds.GroupHierarchySummary.maxDepth,
    )
def list_trivial_fields_GroupSyncInfo(ds: DSLSchema):
    """ List all trivial fields of the GroupSyncInfo type """
    return (
    )
def list_trivial_fields_GroupSyncInfoNode(ds: DSLSchema):
    """ List all trivial fields of the GroupSyncInfoNode type """
    return (
        ds.GroupSyncInfoNode.syncType,
    )
def list_trivial_fields_GroupSyncedToGroupConnection(ds: DSLSchema):
    """ List all trivial fields of the GroupSyncedToGroupConnection type """
    return (
    )
def list_trivial_fields_GroupSyncedToGroupEdge(ds: DSLSchema):
    """ List all trivial fields of the GroupSyncedToGroupEdge type """
    return (
    )
def list_trivial_fields_GroupProvidersConnection(ds: DSLSchema):
    """ List all trivial fields of the GroupProvidersConnection type """
    return (
    )
def list_trivial_fields_GroupProviderEdge(ds: DSLSchema):
    """ List all trivial fields of the GroupProviderEdge type """
    return (
    )
def list_trivial_fields_GroupProviderData(ds: DSLSchema):
    """ List all trivial fields of the GroupProviderData type """
    return (
    )
def list_trivial_fields_GroupProviderAccountDataConnection(ds: DSLSchema):
    """ List all trivial fields of the GroupProviderAccountDataConnection type """
    return (
    )
def list_trivial_fields_GroupProviderAccountDataEdge(ds: DSLSchema):
    """ List all trivial fields of the GroupProviderAccountDataEdge type """
    return (
    )
def list_trivial_fields_GroupProviderAccountData(ds: DSLSchema):
    """ List all trivial fields of the GroupProviderAccountData type """
    return (
    )
def list_trivial_fields_GroupMembershipMetadata(ds: DSLSchema):
    """ List all trivial fields of the GroupMembershipMetadata type """
    return (
        ds.GroupMembershipMetadata.isDirectMember,
        ds.GroupMembershipMetadata.isMemberViaSubGroup,
        ds.GroupMembershipMetadata.isMemberViaSyncedGroup,
        ds.GroupMembershipMetadata.sourceGroupId,
        ds.GroupMembershipMetadata.sourceGroupName,
    )
def list_trivial_user_fields_GroupMembershipMetadata(ds: DSLSchema):
    """ List trivial fields of the GroupMembershipMetadata type accessible to USER role """
    return (
        ds.GroupMembershipMetadata.isDirectMember,
        ds.GroupMembershipMetadata.isMemberViaSubGroup,
        ds.GroupMembershipMetadata.isMemberViaSyncedGroup,
        ds.GroupMembershipMetadata.sourceGroupId,
        ds.GroupMembershipMetadata.sourceGroupName,
    )
def list_trivial_fields_GroupMembershipOrigin(ds: DSLSchema):
    """ List all trivial fields of the GroupMembershipOrigin type """
    return (
        ds.GroupMembershipOrigin.groupId,
        ds.GroupMembershipOrigin.groupName,
    )
def list_trivial_user_fields_GroupMembershipOrigin(ds: DSLSchema):
    """ List trivial fields of the GroupMembershipOrigin type accessible to USER role """
    return (
        ds.GroupMembershipOrigin.groupId,
        ds.GroupMembershipOrigin.groupName,
    )
def list_trivial_fields_GroupHumanMembersDataConnection(ds: DSLSchema):
    """ List all trivial fields of the GroupHumanMembersDataConnection type """
    return (
    )
def list_trivial_fields_GroupHumanMembersDataEdge(ds: DSLSchema):
    """ List all trivial fields of the GroupHumanMembersDataEdge type """
    return (
        ds.GroupHumanMembersDataEdge.bindingType,
        ds.GroupHumanMembersDataEdge.isAndromedaManaged,
    )
def list_trivial_user_fields_GroupHumanMembersDataEdge(ds: DSLSchema):
    """ List trivial fields of the GroupHumanMembersDataEdge type accessible to USER role """
    return (
        ds.GroupHumanMembersDataEdge.bindingType,
        ds.GroupHumanMembersDataEdge.isAndromedaManaged,
    )
def list_trivial_fields_GroupHumanMembersData(ds: DSLSchema):
    """ List all trivial fields of the GroupHumanMembersData type """
    return (
    )
def list_trivial_fields_GroupNonHumanMembersDataConnection(ds: DSLSchema):
    """ List all trivial fields of the GroupNonHumanMembersDataConnection type """
    return (
    )
def list_trivial_fields_GroupNonHumanMembersDataEdge(ds: DSLSchema):
    """ List all trivial fields of the GroupNonHumanMembersDataEdge type """
    return (
        ds.GroupNonHumanMembersDataEdge.node,
    )
def list_trivial_fields_GroupNonHumanMembersData(ds: DSLSchema):
    """ List all trivial fields of the GroupNonHumanMembersData type """
    return (
    )
def list_trivial_fields_GroupMembers(ds: DSLSchema):
    """ List all trivial fields of the GroupMembers type """
    return (
    )
def list_trivial_fields_GroupDataEdge(ds: DSLSchema):
    """ List all trivial fields of the GroupDataEdge type """
    return (
    )
def list_trivial_fields_GroupsConnection(ds: DSLSchema):
    """ List all trivial fields of the GroupsConnection type """
    return (
    )
def list_trivial_fields_IdentityAccessRequestDataConnection(ds: DSLSchema):
    """ List all trivial fields of the IdentityAccessRequestDataConnection type """
    return (
    )
def list_trivial_fields_IdentityAccessRequestDataEdge(ds: DSLSchema):
    """ List all trivial fields of the IdentityAccessRequestDataEdge type """
    return (
    )
def list_trivial_fields_IdentityActiveAccessRequestDataConnection(ds: DSLSchema):
    """ List all trivial fields of the IdentityActiveAccessRequestDataConnection type """
    return (
    )
def list_trivial_fields_IdentityAccessRequestData(ds: DSLSchema):
    """ List all trivial fields of the IdentityAccessRequestData type """
    return (
        ds.IdentityAccessRequestData.requestId,
        ds.IdentityAccessRequestData.policyId,
        ds.IdentityAccessRequestData.policyName,
        ds.IdentityAccessRequestData.policyType,
        ds.IdentityAccessRequestData.accountId,
        ds.IdentityAccessRequestData.accountName,
        ds.IdentityAccessRequestData.startTime,
        ds.IdentityAccessRequestData.updatedAt,
        ds.IdentityAccessRequestData.createdAt,
        ds.IdentityAccessRequestData.duration,
        ds.IdentityAccessRequestData.tags,
        ds.IdentityAccessRequestData.description,
        ds.IdentityAccessRequestData.type,
        ds.IdentityAccessRequestData.expiresIn,
        ds.IdentityAccessRequestData.accountMode,
        ds.IdentityAccessRequestData.assignmentType,
        ds.IdentityAccessRequestData.accessGroupId,
        ds.IdentityAccessRequestData.sessionEndReason,
        ds.IdentityAccessRequestData.eligibilityId,
        ds.IdentityAccessRequestData.viewerReviewAction,
    )
def list_trivial_user_fields_IdentityAccessRequestData(ds: DSLSchema):
    """ List trivial fields of the IdentityAccessRequestData type accessible to USER role """
    return (
        ds.IdentityAccessRequestData.requestId,
        ds.IdentityAccessRequestData.policyId,
        ds.IdentityAccessRequestData.policyName,
        ds.IdentityAccessRequestData.policyType,
        ds.IdentityAccessRequestData.accountId,
        ds.IdentityAccessRequestData.accountName,
        ds.IdentityAccessRequestData.startTime,
        ds.IdentityAccessRequestData.updatedAt,
        ds.IdentityAccessRequestData.createdAt,
        ds.IdentityAccessRequestData.duration,
        ds.IdentityAccessRequestData.tags,
        ds.IdentityAccessRequestData.description,
        ds.IdentityAccessRequestData.type,
        ds.IdentityAccessRequestData.expiresIn,
        ds.IdentityAccessRequestData.accountMode,
        ds.IdentityAccessRequestData.assignmentType,
        ds.IdentityAccessRequestData.accessGroupId,
        ds.IdentityAccessRequestData.sessionEndReason,
        ds.IdentityAccessRequestData.eligibilityId,
        ds.IdentityAccessRequestData.viewerReviewAction,
    )
def list_trivial_fields_AccessRequestAgentStepupData(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestAgentStepupData type """
    return (
        ds.AccessRequestAgentStepupData.agentInstanceId,
        ds.AccessRequestAgentStepupData.toolApplicationId,
        ds.AccessRequestAgentStepupData.agentId,
        ds.AccessRequestAgentStepupData.subjectUserId,
        ds.AccessRequestAgentStepupData.subjectUserGroupId,
        ds.AccessRequestAgentStepupData.agentBlueprintId,
    )
def list_trivial_user_fields_AccessRequestAgentStepupData(ds: DSLSchema):
    """ List trivial fields of the AccessRequestAgentStepupData type accessible to USER role """
    return (
        ds.AccessRequestAgentStepupData.agentInstanceId,
        ds.AccessRequestAgentStepupData.toolApplicationId,
        ds.AccessRequestAgentStepupData.agentId,
        ds.AccessRequestAgentStepupData.subjectUserId,
        ds.AccessRequestAgentStepupData.subjectUserGroupId,
        ds.AccessRequestAgentStepupData.agentBlueprintId,
    )
def list_trivial_fields_AccessRequestAgentStepupPolicy(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestAgentStepupPolicy type """
    return (
        ds.AccessRequestAgentStepupPolicy.toolActions,
        ds.AccessRequestAgentStepupPolicy.accessPolicyId,
    )
def list_trivial_user_fields_AccessRequestAgentStepupPolicy(ds: DSLSchema):
    """ List trivial fields of the AccessRequestAgentStepupPolicy type accessible to USER role """
    return (
        ds.AccessRequestAgentStepupPolicy.toolActions,
        ds.AccessRequestAgentStepupPolicy.accessPolicyId,
    )
def list_trivial_fields_AccessRequestProfileData(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestProfileData type """
    return (
        ds.AccessRequestProfileData.id,
        ds.AccessRequestProfileData.name,
    )
def list_trivial_user_fields_AccessRequestProfileData(ds: DSLSchema):
    """ List trivial fields of the AccessRequestProfileData type accessible to USER role """
    return (
        ds.AccessRequestProfileData.id,
        ds.AccessRequestProfileData.name,
    )
def list_trivial_fields_AccessRequestResourceData(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestResourceData type """
    return (
        ds.AccessRequestResourceData.name,
    )
def list_trivial_user_fields_AccessRequestResourceData(ds: DSLSchema):
    """ List trivial fields of the AccessRequestResourceData type accessible to USER role """
    return (
        ds.AccessRequestResourceData.name,
    )
def list_trivial_fields_IdentityAccessRequestRequesterUserData(ds: DSLSchema):
    """ List all trivial fields of the IdentityAccessRequestRequesterUserData type """
    return (
        ds.IdentityAccessRequestRequesterUserData.id,
        ds.IdentityAccessRequestRequesterUserData.name,
        ds.IdentityAccessRequestRequesterUserData.userName,
        ds.IdentityAccessRequestRequesterUserData.identityOriginType,
    )
def list_trivial_user_fields_IdentityAccessRequestRequesterUserData(ds: DSLSchema):
    """ List trivial fields of the IdentityAccessRequestRequesterUserData type accessible to USER role """
    return (
        ds.IdentityAccessRequestRequesterUserData.id,
        ds.IdentityAccessRequestRequesterUserData.name,
        ds.IdentityAccessRequestRequesterUserData.userName,
        ds.IdentityAccessRequestRequesterUserData.identityOriginType,
    )
def list_trivial_fields_IdentityAccessRequestRequesterData(ds: DSLSchema):
    """ List all trivial fields of the IdentityAccessRequestRequesterData type """
    return (
        ds.IdentityAccessRequestRequesterData.id,
        ds.IdentityAccessRequestRequesterData.type,
        ds.IdentityAccessRequestRequesterData.name,
    )
def list_trivial_user_fields_IdentityAccessRequestRequesterData(ds: DSLSchema):
    """ List trivial fields of the IdentityAccessRequestRequesterData type accessible to USER role """
    return (
        ds.IdentityAccessRequestRequesterData.id,
        ds.IdentityAccessRequestRequesterData.type,
        ds.IdentityAccessRequestRequesterData.name,
    )
def list_trivial_fields_IdentityAccessRequestReviewData(ds: DSLSchema):
    """ List all trivial fields of the IdentityAccessRequestReviewData type """
    return (
        ds.IdentityAccessRequestReviewData.email,
        ds.IdentityAccessRequestReviewData.name,
        ds.IdentityAccessRequestReviewData.status,
        ds.IdentityAccessRequestReviewData.reason,
        ds.IdentityAccessRequestReviewData.reviewerId,
        ds.IdentityAccessRequestReviewData.reviewerType,
        ds.IdentityAccessRequestReviewData.reviewLevel,
        ds.IdentityAccessRequestReviewData.updatedAt,
        ds.IdentityAccessRequestReviewData.isEscalated,
    )
def list_trivial_user_fields_IdentityAccessRequestReviewData(ds: DSLSchema):
    """ List trivial fields of the IdentityAccessRequestReviewData type accessible to USER role """
    return (
        ds.IdentityAccessRequestReviewData.email,
        ds.IdentityAccessRequestReviewData.name,
        ds.IdentityAccessRequestReviewData.status,
        ds.IdentityAccessRequestReviewData.reason,
        ds.IdentityAccessRequestReviewData.reviewerId,
        ds.IdentityAccessRequestReviewData.reviewerType,
        ds.IdentityAccessRequestReviewData.reviewLevel,
        ds.IdentityAccessRequestReviewData.updatedAt,
        ds.IdentityAccessRequestReviewData.isEscalated,
    )
def list_trivial_fields_ProviderDetailsData(ds: DSLSchema):
    """ List all trivial fields of the ProviderDetailsData type """
    return (
        ds.ProviderDetailsData.id,
        ds.ProviderDetailsData.name,
        ds.ProviderDetailsData.type,
        ds.ProviderDetailsData.category,
    )
def list_trivial_user_fields_ProviderDetailsData(ds: DSLSchema):
    """ List trivial fields of the ProviderDetailsData type accessible to USER role """
    return (
        ds.ProviderDetailsData.id,
        ds.ProviderDetailsData.name,
        ds.ProviderDetailsData.type,
    )
def list_trivial_fields_IdentityAccountData(ds: DSLSchema):
    """ List all trivial fields of the IdentityAccountData type """
    return (
        ds.IdentityAccountData.accountId,
        ds.IdentityAccountData.accountName,
        ds.IdentityAccountData.sensitive,
        ds.IdentityAccountData.criticality,
        ds.IdentityAccountData.environment,
        ds.IdentityAccountData.isOwner,
        ds.IdentityAccountData.blastRisk,
        ds.IdentityAccountData.blastRiskLevel,
        ds.IdentityAccountData.isBlastRiskComputed,
        ds.IdentityAccountData.highRiskFrequentlyUsedPermissionsCount,
        ds.IdentityAccountData.highRiskInfrequentlyUsedPermissionsCount,
        ds.IdentityAccountData.highRiskUnusedPermissionsCount,
        ds.IdentityAccountData.lowRiskFrequentlyUsedPermissionsCount,
        ds.IdentityAccountData.lowRiskInfrequentlyUsedPermissionsCount,
        ds.IdentityAccountData.lowRiskUnusedPermissionsCount,
        ds.IdentityAccountData.untrackedPermissionsCount,
        ds.IdentityAccountData.totalPermissions,
        ds.IdentityAccountData.excessivePrivilegeScore,
        ds.IdentityAccountData.unusedPermissionsPercentage,
        ds.IdentityAccountData.isAdmin,
        ds.IdentityAccountData.isRiskAccepted,
        ds.IdentityAccountData.servicesUsed,
        ds.IdentityAccountData.mode,
        ds.IdentityAccountData.accountProviderId,
        ds.IdentityAccountData.identityAccountState,
        ds.IdentityAccountData.computedBlastRisk,
        ds.IdentityAccountData.computedBlastRiskLevel,
        ds.IdentityAccountData.activityCount,
        ds.IdentityAccountData.lastActivityAt,
        ds.IdentityAccountData.accessTypes,
    )
def list_trivial_user_fields_IdentityAccountData(ds: DSLSchema):
    """ List trivial fields of the IdentityAccountData type accessible to USER role """
    return (
        ds.IdentityAccountData.accountId,
        ds.IdentityAccountData.accountName,
    )
def list_trivial_fields_IdentityOriginAccountsSummary(ds: DSLSchema):
    """ List all trivial fields of the IdentityOriginAccountsSummary type """
    return (
        ds.IdentityOriginAccountsSummary.isGlobal,
        ds.IdentityOriginAccountsSummary.localCount,
        ds.IdentityOriginAccountsSummary.crossAccountCount,
    )
def list_trivial_fields_CrossAccountInfo(ds: DSLSchema):
    """ List all trivial fields of the CrossAccountInfo type """
    return (
        ds.CrossAccountInfo.id,
        ds.CrossAccountInfo.name,
    )
def list_trivial_fields_IdentityOriginAccountData(ds: DSLSchema):
    """ List all trivial fields of the IdentityOriginAccountData type """
    return (
        ds.IdentityOriginAccountData.identityOriginType,
        ds.IdentityOriginAccountData.username,
        ds.IdentityOriginAccountData.arn,
        ds.IdentityOriginAccountData.isCrossAccount,
    )
def list_trivial_fields_IdentityOriginAccountDataEdge(ds: DSLSchema):
    """ List all trivial fields of the IdentityOriginAccountDataEdge type """
    return (
    )
def list_trivial_fields_IdentityOriginAccountDataConnection(ds: DSLSchema):
    """ List all trivial fields of the IdentityOriginAccountDataConnection type """
    return (
    )
def list_trivial_fields_IdentityReviewRequestDataConnection(ds: DSLSchema):
    """ List all trivial fields of the IdentityReviewRequestDataConnection type """
    return (
    )
def list_trivial_fields_IdentityReviewRequestDataEdge(ds: DSLSchema):
    """ List all trivial fields of the IdentityReviewRequestDataEdge type """
    return (
    )
def list_trivial_fields_IdentityReviewRequestData(ds: DSLSchema):
    """ List all trivial fields of the IdentityReviewRequestData type """
    return (
        ds.IdentityReviewRequestData.reviewId,
        ds.IdentityReviewRequestData.status,
        ds.IdentityReviewRequestData.reason,
        ds.IdentityReviewRequestData.updatedAt,
    )
def list_trivial_user_fields_IdentityReviewRequestData(ds: DSLSchema):
    """ List trivial fields of the IdentityReviewRequestData type accessible to USER role """
    return (
        ds.IdentityReviewRequestData.status,
        ds.IdentityReviewRequestData.updatedAt,
    )
def list_trivial_fields_IdentityAccountsSummary(ds: DSLSchema):
    """ List all trivial fields of the IdentityAccountsSummary type """
    return (
    )
def list_trivial_fields_IdentityPolicyEligibilityDataConnection(ds: DSLSchema):
    """ List all trivial fields of the IdentityPolicyEligibilityDataConnection type """
    return (
    )
def list_trivial_fields_IdentityPolicyEligibilityDataEdge(ds: DSLSchema):
    """ List all trivial fields of the IdentityPolicyEligibilityDataEdge type """
    return (
    )
def list_trivial_fields_IdentityPolicyEligibilityData(ds: DSLSchema):
    """ List all trivial fields of the IdentityPolicyEligibilityData type """
    return (
        ds.IdentityPolicyEligibilityData.policyId,
        ds.IdentityPolicyEligibilityData.policyName,
        ds.IdentityPolicyEligibilityData.policyType,
        ds.IdentityPolicyEligibilityData.accountId,
        ds.IdentityPolicyEligibilityData.accountName,
        ds.IdentityPolicyEligibilityData.identityId,
        ds.IdentityPolicyEligibilityData.providerId,
        ds.IdentityPolicyEligibilityData.eligibilityIds,
        ds.IdentityPolicyEligibilityData.bindingType,
        ds.IdentityPolicyEligibilityData.blastRisk,
    )
def list_trivial_fields_EligibleResourceGroupEdge(ds: DSLSchema):
    """ List all trivial fields of the EligibleResourceGroupEdge type """
    return (
    )
def list_trivial_fields_EligibleResourceGroupsConnection(ds: DSLSchema):
    """ List all trivial fields of the EligibleResourceGroupsConnection type """
    return (
    )
def list_trivial_fields_EligibleResourceGroup(ds: DSLSchema):
    """ List all trivial fields of the EligibleResourceGroup type """
    return (
        ds.EligibleResourceGroup.id,
        ds.EligibleResourceGroup.name,
        ds.EligibleResourceGroup.eligibilityId,
    )
def list_trivial_user_fields_EligibleResourceGroup(ds: DSLSchema):
    """ List trivial fields of the EligibleResourceGroup type accessible to USER role """
    return (
        ds.EligibleResourceGroup.id,
        ds.EligibleResourceGroup.name,
    )
def list_trivial_fields_EligibleUserIncarnationsConnection(ds: DSLSchema):
    """ List all trivial fields of the EligibleUserIncarnationsConnection type """
    return (
    )
def list_trivial_fields_EligibleUserIncarnationEdge(ds: DSLSchema):
    """ List all trivial fields of the EligibleUserIncarnationEdge type """
    return (
    )
def list_trivial_fields_EligibleUserIncarnation(ds: DSLSchema):
    """ List all trivial fields of the EligibleUserIncarnation type """
    return (
        ds.EligibleUserIncarnation.userId,
        ds.EligibleUserIncarnation.name,
        ds.EligibleUserIncarnation.username,
        ds.EligibleUserIncarnation.identityOriginType,
    )
def list_trivial_fields_IdentityPolicyEligibilityConstraints(ds: DSLSchema):
    """ List all trivial fields of the IdentityPolicyEligibilityConstraints type """
    return (
        ds.IdentityPolicyEligibilityConstraints.scopeType,
    )
def list_trivial_user_fields_IdentityPolicyEligibilityConstraints(ds: DSLSchema):
    """ List trivial fields of the IdentityPolicyEligibilityConstraints type accessible to USER role """
    return (
        ds.IdentityPolicyEligibilityConstraints.scopeType,
    )
def list_trivial_fields_PolicyAccessRequestProfile(ds: DSLSchema):
    """ List all trivial fields of the PolicyAccessRequestProfile type """
    return (
        ds.PolicyAccessRequestProfile.policyRequestReviewers,
    )
def list_trivial_user_fields_PolicyAccessRequestProfile(ds: DSLSchema):
    """ List trivial fields of the PolicyAccessRequestProfile type accessible to USER role """
    return (
        ds.PolicyAccessRequestProfile.policyRequestReviewers,
    )
def list_trivial_fields_PolicyRequestReviewer(ds: DSLSchema):
    """ List all trivial fields of the PolicyRequestReviewer type """
    return (
        ds.PolicyRequestReviewer.level,
        ds.PolicyRequestReviewer.minimumRequiredApprovals,
    )
def list_trivial_user_fields_PolicyRequestReviewer(ds: DSLSchema):
    """ List trivial fields of the PolicyRequestReviewer type accessible to USER role """
    return (
        ds.PolicyRequestReviewer.level,
        ds.PolicyRequestReviewer.minimumRequiredApprovals,
    )
def list_trivial_fields_ReviewerDetails(ds: DSLSchema):
    """ List all trivial fields of the ReviewerDetails type """
    return (
        ds.ReviewerDetails.name,
        ds.ReviewerDetails.email,
    )
def list_trivial_user_fields_ReviewerDetails(ds: DSLSchema):
    """ List trivial fields of the ReviewerDetails type accessible to USER role """
    return (
        ds.ReviewerDetails.name,
        ds.ReviewerDetails.email,
    )
def list_trivial_fields_IdentityAccessRequestSummaryData(ds: DSLSchema):
    """ List all trivial fields of the IdentityAccessRequestSummaryData type """
    return (
    )
def list_trivial_fields_IdentityActiveAccessRequestSummaryData(ds: DSLSchema):
    """ List all trivial fields of the IdentityActiveAccessRequestSummaryData type """
    return (
        ds.IdentityActiveAccessRequestSummaryData.requestId,
        ds.IdentityActiveAccessRequestSummaryData.startTime,
        ds.IdentityActiveAccessRequestSummaryData.duration,
        ds.IdentityActiveAccessRequestSummaryData.type,
        ds.IdentityActiveAccessRequestSummaryData.accountName,
        ds.IdentityActiveAccessRequestSummaryData.requesterName,
    )
def list_trivial_user_fields_IdentityActiveAccessRequestSummaryData(ds: DSLSchema):
    """ List trivial fields of the IdentityActiveAccessRequestSummaryData type accessible to USER role """
    return (
        ds.IdentityActiveAccessRequestSummaryData.requestId,
        ds.IdentityActiveAccessRequestSummaryData.accountName,
        ds.IdentityActiveAccessRequestSummaryData.requesterName,
    )
def list_trivial_fields_IdentityAccessRequestSummaryByType(ds: DSLSchema):
    """ List all trivial fields of the IdentityAccessRequestSummaryByType type """
    return (
        ds.IdentityAccessRequestSummaryByType.type,
        ds.IdentityAccessRequestSummaryByType.completedCount,
    )
def list_trivial_fields_IdentityPoliciesDataConnection(ds: DSLSchema):
    """ List all trivial fields of the IdentityPoliciesDataConnection type """
    return (
    )
def list_trivial_fields_IdentityPolicyDataEdge(ds: DSLSchema):
    """ List all trivial fields of the IdentityPolicyDataEdge type """
    return (
    )
def list_trivial_fields_IdentityPolicyData(ds: DSLSchema):
    """ List all trivial fields of the IdentityPolicyData type """
    return (
        ds.IdentityPolicyData.policyId,
        ds.IdentityPolicyData.policyName,
        ds.IdentityPolicyData.policyType,
        ds.IdentityPolicyData.blastRisk,
        ds.IdentityPolicyData.blastRiskLevel,
        ds.IdentityPolicyData.isBlastRiskComputed,
        ds.IdentityPolicyData.policyLastUsedAt,
        ds.IdentityPolicyData.policyLastUsedAtDataSource,
        ds.IdentityPolicyData.hasAdminPermissions,
        ds.IdentityPolicyData.excessivePrivilegeScore,
        ds.IdentityPolicyData.highRiskFrequentlyUsedPermissionsCount,
        ds.IdentityPolicyData.highRiskInfrequentlyUsedPermissionsCount,
        ds.IdentityPolicyData.highRiskUnusedPermissionsCount,
        ds.IdentityPolicyData.lowRiskFrequentlyUsedPermissionsCount,
        ds.IdentityPolicyData.lowRiskInfrequentlyUsedPermissionsCount,
        ds.IdentityPolicyData.lowRiskUnusedPermissionsCount,
        ds.IdentityPolicyData.unusedPermissionsPercentage,
        ds.IdentityPolicyData.untrackedPermissionsCount,
        ds.IdentityPolicyData.roleTrustDocument,
    )
def list_trivial_user_fields_IdentityPolicyData(ds: DSLSchema):
    """ List trivial fields of the IdentityPolicyData type accessible to USER role """
    return (
        ds.IdentityPolicyData.policyType,
    )
def list_trivial_fields_PermissionsDataConnection(ds: DSLSchema):
    """ List all trivial fields of the PermissionsDataConnection type """
    return (
    )
def list_trivial_fields_PermissionsDataEdge(ds: DSLSchema):
    """ List all trivial fields of the PermissionsDataEdge type """
    return (
    )
def list_trivial_fields_PermissionsData(ds: DSLSchema):
    """ List all trivial fields of the PermissionsData type """
    return (
        ds.PermissionsData.permissionName,
        ds.PermissionsData.riskLevel,
        ds.PermissionsData.accessLevel,
        ds.PermissionsData.serviceName,
        ds.PermissionsData.used,
        ds.PermissionsData.usageLevel,
    )
def list_trivial_user_fields_PermissionsData(ds: DSLSchema):
    """ List trivial fields of the PermissionsData type accessible to USER role """
    return (
        ds.PermissionsData.permissionName,
        ds.PermissionsData.riskLevel,
        ds.PermissionsData.accessLevel,
        ds.PermissionsData.serviceName,
        ds.PermissionsData.usageLevel,
    )
def list_trivial_fields_UnifiedIdentityAccountPolicyRecommendation(ds: DSLSchema):
    """ List all trivial fields of the UnifiedIdentityAccountPolicyRecommendation type """
    return (
        ds.UnifiedIdentityAccountPolicyRecommendation.jsonData,
        ds.UnifiedIdentityAccountPolicyRecommendation.blastRisk,
        ds.UnifiedIdentityAccountPolicyRecommendation.blastRiskLevel,
        ds.UnifiedIdentityAccountPolicyRecommendation.recommendedPolicyName,
        ds.UnifiedIdentityAccountPolicyRecommendation.providerPolicyType,
        ds.UnifiedIdentityAccountPolicyRecommendation.responseType,
    )
def list_trivial_fields_AccountPolicyDetailsConnection(ds: DSLSchema):
    """ List all trivial fields of the AccountPolicyDetailsConnection type """
    return (
    )
def list_trivial_fields_AccountPolicyDetailsEdge(ds: DSLSchema):
    """ List all trivial fields of the AccountPolicyDetailsEdge type """
    return (
    )
def list_trivial_fields_AccountPolicyDetails(ds: DSLSchema):
    """ List all trivial fields of the AccountPolicyDetails type """
    return (
        ds.AccountPolicyDetails.externalId,
        ds.AccountPolicyDetails.name,
        ds.AccountPolicyDetails.type,
        ds.AccountPolicyDetails.jsonData,
    )
def list_trivial_user_fields_AccountPolicyDetails(ds: DSLSchema):
    """ List trivial fields of the AccountPolicyDetails type accessible to USER role """
    return (
        ds.AccountPolicyDetails.externalId,
        ds.AccountPolicyDetails.name,
        ds.AccountPolicyDetails.type,
        ds.AccountPolicyDetails.jsonData,
    )
def list_trivial_fields_PermissionsSummary(ds: DSLSchema):
    """ List all trivial fields of the PermissionsSummary type """
    return (
        ds.PermissionsSummary.totalPermissionsCount,
        ds.PermissionsSummary.usedPermissionsCount,
        ds.PermissionsSummary.unusedPermissionsCount,
        ds.PermissionsSummary.highRiskPermissionsCount,
        ds.PermissionsSummary.lowRiskPermissionsCount,
        ds.PermissionsSummary.unusedPermissionsPercentage,
        ds.PermissionsSummary.untrackedPermissionsCount,
        ds.PermissionsSummary.effectivePermissionLabel,
    )
def list_trivial_user_fields_PermissionsSummary(ds: DSLSchema):
    """ List trivial fields of the PermissionsSummary type accessible to USER role """
    return (
        ds.PermissionsSummary.totalPermissionsCount,
        ds.PermissionsSummary.usedPermissionsCount,
        ds.PermissionsSummary.unusedPermissionsCount,
        ds.PermissionsSummary.highRiskPermissionsCount,
        ds.PermissionsSummary.lowRiskPermissionsCount,
        ds.PermissionsSummary.untrackedPermissionsCount,
        ds.PermissionsSummary.effectivePermissionLabel,
    )
def list_trivial_fields_PermissionsAccessLevelSummary(ds: DSLSchema):
    """ List all trivial fields of the PermissionsAccessLevelSummary type """
    return (
        ds.PermissionsAccessLevelSummary.accessLevel,
        ds.PermissionsAccessLevelSummary.totalPermissionsCount,
        ds.PermissionsAccessLevelSummary.usedPermissionsCount,
        ds.PermissionsAccessLevelSummary.unusedPermissionsCount,
        ds.PermissionsAccessLevelSummary.highRiskPermissionsCount,
        ds.PermissionsAccessLevelSummary.lowRiskPermissionsCount,
        ds.PermissionsAccessLevelSummary.untrackedPermissionsCount,
    )
def list_trivial_user_fields_PermissionsAccessLevelSummary(ds: DSLSchema):
    """ List trivial fields of the PermissionsAccessLevelSummary type accessible to USER role """
    return (
        ds.PermissionsAccessLevelSummary.accessLevel,
        ds.PermissionsAccessLevelSummary.totalPermissionsCount,
        ds.PermissionsAccessLevelSummary.usedPermissionsCount,
        ds.PermissionsAccessLevelSummary.unusedPermissionsCount,
        ds.PermissionsAccessLevelSummary.highRiskPermissionsCount,
        ds.PermissionsAccessLevelSummary.lowRiskPermissionsCount,
        ds.PermissionsAccessLevelSummary.untrackedPermissionsCount,
    )
def list_trivial_fields_IdentityPermissionsDataConnection(ds: DSLSchema):
    """ List all trivial fields of the IdentityPermissionsDataConnection type """
    return (
    )
def list_trivial_fields_IdentityPermissionsDataEdge(ds: DSLSchema):
    """ List all trivial fields of the IdentityPermissionsDataEdge type """
    return (
    )
def list_trivial_fields_IdentityPermissionsData(ds: DSLSchema):
    """ List all trivial fields of the IdentityPermissionsData type """
    return (
        ds.IdentityPermissionsData.permissionName,
        ds.IdentityPermissionsData.riskLevel,
        ds.IdentityPermissionsData.accessLevel,
        ds.IdentityPermissionsData.serviceName,
        ds.IdentityPermissionsData.used,
        ds.IdentityPermissionsData.usageLevel,
    )
def list_trivial_fields_RiskAccessLevels(ds: DSLSchema):
    """ List all trivial fields of the RiskAccessLevels type """
    return (
        ds.RiskAccessLevels.accessLevelUnspecifiedCount,
        ds.RiskAccessLevels.accessLevelListCount,
        ds.RiskAccessLevels.accessLevelWriteTagCount,
        ds.RiskAccessLevels.accessLevelDeleteTagCount,
        ds.RiskAccessLevels.accessLevelReadMetadataCount,
        ds.RiskAccessLevels.accessLevelReadDataCount,
        ds.RiskAccessLevels.accessLevelWriteMetadataCount,
        ds.RiskAccessLevels.accessLevelCreateCount,
        ds.RiskAccessLevels.accessLevelWriteDataCount,
        ds.RiskAccessLevels.accessLevelDeleteDataCount,
        ds.RiskAccessLevels.accessLevelDeleteCount,
        ds.RiskAccessLevels.accessLevelPermissionsManagementCount,
    )
def list_trivial_fields_IdentitiesConnection(ds: DSLSchema):
    """ List all trivial fields of the IdentitiesConnection type """
    return (
        ds.IdentitiesConnection.identityIds,
    )
def list_trivial_user_fields_IdentitiesConnection(ds: DSLSchema):
    """ List trivial fields of the IdentitiesConnection type accessible to USER role """
    return (
        ds.IdentitiesConnection.identityIds,
    )
def list_trivial_fields_IdentitiesSummary(ds: DSLSchema):
    """ List all trivial fields of the IdentitiesSummary type """
    return (
    )
def list_trivial_fields_Identity(ds: DSLSchema):
    """ List all trivial fields of the Identity type """
    return (
        ds.Identity.id,
        ds.Identity.name,
        ds.Identity.username,
        ds.Identity.email,
        ds.Identity.state,
        ds.Identity.type,
        ds.Identity.blastRisk,
        ds.Identity.blastRiskLevel,
        ds.Identity.isBlastRiskComputed,
        ds.Identity.externalRiskLevel,
        ds.Identity.risk,
        ds.Identity.riskLevel,
        ds.Identity.isSuperAdmin,
        ds.Identity.activityCount,
        ds.Identity.lastActivityAt,
        ds.Identity.createdAt,
        ds.Identity.lastUpdatedAt,
        ds.Identity.numAgents,
        ds.Identity.hasAgentAccess,
        ds.Identity.updatedAt,
        ds.Identity.geolocationAnomalySignificance,
        ds.Identity.untrustedGeolocationSignificance,
        ds.Identity.adminScopeCount,
        ds.Identity.adDomain,
        ds.Identity.organizationalUnit,
        ds.Identity.staleReason,
        ds.Identity.identityDeleted,
    )
def list_trivial_user_fields_Identity(ds: DSLSchema):
    """ List trivial fields of the Identity type accessible to USER role """
    return (
        ds.Identity.id,
        ds.Identity.name,
        ds.Identity.username,
        ds.Identity.email,
        ds.Identity.state,
        ds.Identity.type,
        ds.Identity.blastRisk,
        ds.Identity.risk,
        ds.Identity.activityCount,
        ds.Identity.lastActivityAt,
        ds.Identity.numAgents,
        ds.Identity.adDomain,
        ds.Identity.organizationalUnit,
        ds.Identity.staleReason,
        ds.Identity.identityDeleted,
    )
def list_trivial_fields_IdentityInternalMetadata(ds: DSLSchema):
    """ List all trivial fields of the IdentityInternalMetadata type """
    return (
        ds.IdentityInternalMetadata.isManager,
        ds.IdentityInternalMetadata.highExternalRiskOccurrences,
        ds.IdentityInternalMetadata.keysCount,
        ds.IdentityInternalMetadata.keysRotationPastDueCount,
        ds.IdentityInternalMetadata.hasEnabledKey,
        ds.IdentityInternalMetadata.hasDeactivatedKey,
        ds.IdentityInternalMetadata.hasExpiredKey,
        ds.IdentityInternalMetadata.hasNoExpiryKey,
        ds.IdentityInternalMetadata.hasKeyExpiringLessThan14Days,
        ds.IdentityInternalMetadata.hasKeyExpiring1430Days,
        ds.IdentityInternalMetadata.hasKeyExpiring3090Days,
        ds.IdentityInternalMetadata.hasKeyExpiring90DaysPlus,
        ds.IdentityInternalMetadata.accessKeysCappedCount,
        ds.IdentityInternalMetadata.userDomain,
        ds.IdentityInternalMetadata.managerIds,
        ds.IdentityInternalMetadata.providerIds,
        ds.IdentityInternalMetadata.providerCategories,
        ds.IdentityInternalMetadata.managerChainIds,
    )
def list_trivial_fields_UserAttributeEntry(ds: DSLSchema):
    """ List all trivial fields of the UserAttributeEntry type """
    return (
        ds.UserAttributeEntry.key,
        ds.UserAttributeEntry.values,
    )
def list_trivial_user_fields_UserAttributeEntry(ds: DSLSchema):
    """ List trivial fields of the UserAttributeEntry type accessible to USER role """
    return (
        ds.UserAttributeEntry.key,
        ds.UserAttributeEntry.values,
    )
def list_trivial_fields_UserAttributeEdge(ds: DSLSchema):
    """ List all trivial fields of the UserAttributeEdge type """
    return (
    )
def list_trivial_fields_UserAttributesConnection(ds: DSLSchema):
    """ List all trivial fields of the UserAttributesConnection type """
    return (
    )
def list_trivial_fields_UserAttributeKeyValueEntry(ds: DSLSchema):
    """ List all trivial fields of the UserAttributeKeyValueEntry type """
    return (
        ds.UserAttributeKeyValueEntry.value,
    )
def list_trivial_user_fields_UserAttributeKeyValueEntry(ds: DSLSchema):
    """ List trivial fields of the UserAttributeKeyValueEntry type accessible to USER role """
    return (
        ds.UserAttributeKeyValueEntry.value,
    )
def list_trivial_fields_UserAttributeKeyValueEdge(ds: DSLSchema):
    """ List all trivial fields of the UserAttributeKeyValueEdge type """
    return (
    )
def list_trivial_fields_UserAttributeKeyValuesConnection(ds: DSLSchema):
    """ List all trivial fields of the UserAttributeKeyValuesConnection type """
    return (
    )
def list_trivial_fields_UserAttributeKeyEntry(ds: DSLSchema):
    """ List all trivial fields of the UserAttributeKeyEntry type """
    return (
        ds.UserAttributeKeyEntry.key,
    )
def list_trivial_user_fields_UserAttributeKeyEntry(ds: DSLSchema):
    """ List trivial fields of the UserAttributeKeyEntry type accessible to USER role """
    return (
        ds.UserAttributeKeyEntry.key,
    )
def list_trivial_fields_UserAttributeValueCount(ds: DSLSchema):
    """ List all trivial fields of the UserAttributeValueCount type """
    return (
        ds.UserAttributeValueCount.value,
        ds.UserAttributeValueCount.identityCount,
    )
def list_trivial_user_fields_UserAttributeValueCount(ds: DSLSchema):
    """ List trivial fields of the UserAttributeValueCount type accessible to USER role """
    return (
        ds.UserAttributeValueCount.value,
        ds.UserAttributeValueCount.identityCount,
    )
def list_trivial_fields_UserAttributeValueCountEdge(ds: DSLSchema):
    """ List all trivial fields of the UserAttributeValueCountEdge type """
    return (
    )
def list_trivial_fields_UserAttributeValueCountsConnection(ds: DSLSchema):
    """ List all trivial fields of the UserAttributeValueCountsConnection type """
    return (
    )
def list_trivial_fields_UserAttributeKeyEdge(ds: DSLSchema):
    """ List all trivial fields of the UserAttributeKeyEdge type """
    return (
    )
def list_trivial_fields_UserAttributeKeysConnection(ds: DSLSchema):
    """ List all trivial fields of the UserAttributeKeysConnection type """
    return (
    )
def list_trivial_fields_GroupAttributeEntry(ds: DSLSchema):
    """ List all trivial fields of the GroupAttributeEntry type """
    return (
        ds.GroupAttributeEntry.key,
        ds.GroupAttributeEntry.values,
    )
def list_trivial_user_fields_GroupAttributeEntry(ds: DSLSchema):
    """ List trivial fields of the GroupAttributeEntry type accessible to USER role """
    return (
        ds.GroupAttributeEntry.key,
        ds.GroupAttributeEntry.values,
    )
def list_trivial_fields_GroupAttributeEdge(ds: DSLSchema):
    """ List all trivial fields of the GroupAttributeEdge type """
    return (
    )
def list_trivial_fields_GroupAttributesConnection(ds: DSLSchema):
    """ List all trivial fields of the GroupAttributesConnection type """
    return (
    )
def list_trivial_fields_GroupAttributeKeyValueEntry(ds: DSLSchema):
    """ List all trivial fields of the GroupAttributeKeyValueEntry type """
    return (
        ds.GroupAttributeKeyValueEntry.value,
    )
def list_trivial_user_fields_GroupAttributeKeyValueEntry(ds: DSLSchema):
    """ List trivial fields of the GroupAttributeKeyValueEntry type accessible to USER role """
    return (
        ds.GroupAttributeKeyValueEntry.value,
    )
def list_trivial_fields_GroupAttributeKeyValueEdge(ds: DSLSchema):
    """ List all trivial fields of the GroupAttributeKeyValueEdge type """
    return (
    )
def list_trivial_fields_GroupAttributeKeyValuesConnection(ds: DSLSchema):
    """ List all trivial fields of the GroupAttributeKeyValuesConnection type """
    return (
    )
def list_trivial_fields_GroupAttributeKeyEntry(ds: DSLSchema):
    """ List all trivial fields of the GroupAttributeKeyEntry type """
    return (
        ds.GroupAttributeKeyEntry.key,
    )
def list_trivial_user_fields_GroupAttributeKeyEntry(ds: DSLSchema):
    """ List trivial fields of the GroupAttributeKeyEntry type accessible to USER role """
    return (
        ds.GroupAttributeKeyEntry.key,
    )
def list_trivial_fields_GroupAttributeKeyEdge(ds: DSLSchema):
    """ List all trivial fields of the GroupAttributeKeyEdge type """
    return (
    )
def list_trivial_fields_GroupAttributeKeysConnection(ds: DSLSchema):
    """ List all trivial fields of the GroupAttributeKeysConnection type """
    return (
    )
def list_trivial_fields_IdentityGroupMembershipConnection(ds: DSLSchema):
    """ List all trivial fields of the IdentityGroupMembershipConnection type """
    return (
    )
def list_trivial_fields_IdentityGroupMembershipEdge(ds: DSLSchema):
    """ List all trivial fields of the IdentityGroupMembershipEdge type """
    return (
        ds.IdentityGroupMembershipEdge.bindingType,
        ds.IdentityGroupMembershipEdge.isAndromedaManaged,
    )
def list_trivial_user_fields_IdentityGroupMembershipEdge(ds: DSLSchema):
    """ List trivial fields of the IdentityGroupMembershipEdge type accessible to USER role """
    return (
        ds.IdentityGroupMembershipEdge.bindingType,
        ds.IdentityGroupMembershipEdge.isAndromedaManaged,
    )
def list_trivial_fields_AccessKeysDataEdge(ds: DSLSchema):
    """ List all trivial fields of the AccessKeysDataEdge type """
    return (
    )
def list_trivial_fields_AccessKeyDataConnection(ds: DSLSchema):
    """ List all trivial fields of the AccessKeyDataConnection type """
    return (
        ds.AccessKeyDataConnection.accessKeyIds,
    )
def list_trivial_fields_AccessKeysSummary(ds: DSLSchema):
    """ List all trivial fields of the AccessKeysSummary type """
    return (
        ds.AccessKeysSummary.rotationPastDueCount,
        ds.AccessKeysSummary.accessKeysCount,
        ds.AccessKeysSummary.accessKeyInactive365DaysPlus,
        ds.AccessKeysSummary.accessKeyInactive180365Days,
        ds.AccessKeysSummary.accessKeyInactive90180Days,
        ds.AccessKeysSummary.accessKeyInactive3090Days,
    )
def list_trivial_user_fields_AccessKeysSummary(ds: DSLSchema):
    """ List trivial fields of the AccessKeysSummary type accessible to USER role """
    return (
        ds.AccessKeysSummary.rotationPastDueCount,
        ds.AccessKeysSummary.accessKeysCount,
        ds.AccessKeysSummary.accessKeyInactive365DaysPlus,
        ds.AccessKeysSummary.accessKeyInactive180365Days,
        ds.AccessKeysSummary.accessKeyInactive90180Days,
        ds.AccessKeysSummary.accessKeyInactive3090Days,
    )
def list_trivial_fields_GroupedByKeyStatus(ds: DSLSchema):
    """ List all trivial fields of the GroupedByKeyStatus type """
    return (
        ds.GroupedByKeyStatus.keyStatus,
        ds.GroupedByKeyStatus.count,
    )
def list_trivial_user_fields_GroupedByKeyStatus(ds: DSLSchema):
    """ List trivial fields of the GroupedByKeyStatus type accessible to USER role """
    return (
        ds.GroupedByKeyStatus.keyStatus,
        ds.GroupedByKeyStatus.count,
    )
def list_trivial_fields_KeysMetadataBucketSummaryData(ds: DSLSchema):
    """ List all trivial fields of the KeysMetadataBucketSummaryData type """
    return (
        ds.KeysMetadataBucketSummaryData.metadata,
    )
def list_trivial_user_fields_KeysMetadataBucketSummaryData(ds: DSLSchema):
    """ List trivial fields of the KeysMetadataBucketSummaryData type accessible to USER role """
    return (
        ds.KeysMetadataBucketSummaryData.metadata,
    )
def list_trivial_fields_KeysMetadataBucketSummary(ds: DSLSchema):
    """ List all trivial fields of the KeysMetadataBucketSummary type """
    return (
        ds.KeysMetadataBucketSummary.totalKeys,
        ds.KeysMetadataBucketSummary.totalExpiryKeysCount,
        ds.KeysMetadataBucketSummary.noExpiryKeysCount,
        ds.KeysMetadataBucketSummary.expiryNotSupportedKeysCount,
    )
def list_trivial_user_fields_KeysMetadataBucketSummary(ds: DSLSchema):
    """ List trivial fields of the KeysMetadataBucketSummary type accessible to USER role """
    return (
        ds.KeysMetadataBucketSummary.totalKeys,
        ds.KeysMetadataBucketSummary.totalExpiryKeysCount,
        ds.KeysMetadataBucketSummary.noExpiryKeysCount,
        ds.KeysMetadataBucketSummary.expiryNotSupportedKeysCount,
    )
def list_trivial_fields_PoliciesSummary(ds: DSLSchema):
    """ List all trivial fields of the PoliciesSummary type """
    return (
    )
def list_trivial_fields_IdentityProvidersGroupedByType(ds: DSLSchema):
    """ List all trivial fields of the IdentityProvidersGroupedByType type """
    return (
        ds.IdentityProvidersGroupedByType.type,
        ds.IdentityProvidersGroupedByType.category,
        ds.IdentityProvidersGroupedByType.count,
    )
def list_trivial_user_fields_IdentityProvidersGroupedByType(ds: DSLSchema):
    """ List trivial fields of the IdentityProvidersGroupedByType type accessible to USER role """
    return (
        ds.IdentityProvidersGroupedByType.type,
        ds.IdentityProvidersGroupedByType.category,
        ds.IdentityProvidersGroupedByType.count,
    )
def list_trivial_fields_IdentityGroupedByRiskLevel(ds: DSLSchema):
    """ List all trivial fields of the IdentityGroupedByRiskLevel type """
    return (
        ds.IdentityGroupedByRiskLevel.riskLevel,
        ds.IdentityGroupedByRiskLevel.count,
    )
def list_trivial_user_fields_IdentityGroupedByRiskLevel(ds: DSLSchema):
    """ List trivial fields of the IdentityGroupedByRiskLevel type accessible to USER role """
    return (
        ds.IdentityGroupedByRiskLevel.riskLevel,
        ds.IdentityGroupedByRiskLevel.count,
    )
def list_trivial_fields_IdentityGroupedByBlastRiskLevel(ds: DSLSchema):
    """ List all trivial fields of the IdentityGroupedByBlastRiskLevel type """
    return (
        ds.IdentityGroupedByBlastRiskLevel.blastRiskLevel,
        ds.IdentityGroupedByBlastRiskLevel.count,
    )
def list_trivial_fields_IdentityGroupedByHrType(ds: DSLSchema):
    """ List all trivial fields of the IdentityGroupedByHrType type """
    return (
        ds.IdentityGroupedByHrType.hrType,
        ds.IdentityGroupedByHrType.count,
    )
def list_trivial_fields_IdentityGroupedByRiskLevelAndHrType(ds: DSLSchema):
    """ List all trivial fields of the IdentityGroupedByRiskLevelAndHrType type """
    return (
        ds.IdentityGroupedByRiskLevelAndHrType.hrType,
        ds.IdentityGroupedByRiskLevelAndHrType.riskLevel,
        ds.IdentityGroupedByRiskLevelAndHrType.count,
    )
def list_trivial_fields_IdentityGroupedByGeo(ds: DSLSchema):
    """ List all trivial fields of the IdentityGroupedByGeo type """
    return (
        ds.IdentityGroupedByGeo.count,
    )
def list_trivial_fields_IdentityGroupedByCountry(ds: DSLSchema):
    """ List all trivial fields of the IdentityGroupedByCountry type """
    return (
        ds.IdentityGroupedByCountry.country,
        ds.IdentityGroupedByCountry.count,
    )
def list_trivial_fields_IdentityGroupedByJml(ds: DSLSchema):
    """ List all trivial fields of the IdentityGroupedByJml type """
    return (
        ds.IdentityGroupedByJml.jml,
        ds.IdentityGroupedByJml.count,
    )
def list_trivial_fields_IdentityGroupedByRiskFactor(ds: DSLSchema):
    """ List all trivial fields of the IdentityGroupedByRiskFactor type """
    return (
        ds.IdentityGroupedByRiskFactor.factor,
        ds.IdentityGroupedByRiskFactor.type,
        ds.IdentityGroupedByRiskFactor.count,
    )
def list_trivial_fields_IdentityGroupedByRiskCategory(ds: DSLSchema):
    """ List all trivial fields of the IdentityGroupedByRiskCategory type """
    return (
        ds.IdentityGroupedByRiskCategory.category,
        ds.IdentityGroupedByRiskCategory.count,
    )
def list_trivial_fields_IdentityGroupedByRiskCategorySummary(ds: DSLSchema):
    """ List all trivial fields of the IdentityGroupedByRiskCategorySummary type """
    return (
        ds.IdentityGroupedByRiskCategorySummary.count,
    )
def list_trivial_fields_IdentityGroupedByState(ds: DSLSchema):
    """ List all trivial fields of the IdentityGroupedByState type """
    return (
        ds.IdentityGroupedByState.state,
        ds.IdentityGroupedByState.count,
    )
def list_trivial_fields_HighRiskIdentityGroupedByChanges(ds: DSLSchema):
    """ List all trivial fields of the HighRiskIdentityGroupedByChanges type """
    return (
        ds.HighRiskIdentityGroupedByChanges.changeType,
        ds.HighRiskIdentityGroupedByChanges.count,
    )
def list_trivial_fields_IdentityGroupedByAccessKeysCount(ds: DSLSchema):
    """ List all trivial fields of the IdentityGroupedByAccessKeysCount type """
    return (
        ds.IdentityGroupedByAccessKeysCount.singleAccessKeyCount,
        ds.IdentityGroupedByAccessKeysCount.multipleAccessKeysCount,
    )
def list_trivial_fields_IdentityGroupedByMfaStrength(ds: DSLSchema):
    """ List all trivial fields of the IdentityGroupedByMfaStrength type """
    return (
        ds.IdentityGroupedByMfaStrength.mfaStrength,
        ds.IdentityGroupedByMfaStrength.count,
    )
def list_trivial_fields_IdentityGroupedBySignificance(ds: DSLSchema):
    """ List all trivial fields of the IdentityGroupedBySignificance type """
    return (
        ds.IdentityGroupedBySignificance.significance,
        ds.IdentityGroupedBySignificance.count,
        ds.IdentityGroupedBySignificance.acceptedCount,
    )
def list_trivial_fields_IdentityGroupedByEnvironment(ds: DSLSchema):
    """ List all trivial fields of the IdentityGroupedByEnvironment type """
    return (
        ds.IdentityGroupedByEnvironment.environment,
        ds.IdentityGroupedByEnvironment.count,
    )
def list_trivial_fields_IdentityEdge(ds: DSLSchema):
    """ List all trivial fields of the IdentityEdge type """
    return (
    )
def list_trivial_fields_ActivityEdge(ds: DSLSchema):
    """ List all trivial fields of the ActivityEdge type """
    return (
    )
def list_trivial_fields_PrincipalData(ds: DSLSchema):
    """ List all trivial fields of the PrincipalData type """
    return (
        ds.PrincipalData.type,
        ds.PrincipalData.id,
        ds.PrincipalData.name,
        ds.PrincipalData.providerId,
        ds.PrincipalData.integrationId,
        ds.PrincipalData.accountId,
        ds.PrincipalData.accountName,
        ds.PrincipalData.principalOriginType,
        ds.PrincipalData.idInOrigin,
        ds.PrincipalData.identityId,
    )
def list_trivial_fields_OutgoingTrust(ds: DSLSchema):
    """ List all trivial fields of the OutgoingTrust type """
    return (
        ds.OutgoingTrust.principalAccountId,
        ds.OutgoingTrust.principalAccountName,
        ds.OutgoingTrust.principalAccountMode,
        ds.OutgoingTrust.principalId,
        ds.OutgoingTrust.principalName,
        ds.OutgoingTrust.policyType,
        ds.OutgoingTrust.blastRisk,
    )
def list_trivial_user_fields_OutgoingTrust(ds: DSLSchema):
    """ List trivial fields of the OutgoingTrust type accessible to USER role """
    return (
        ds.OutgoingTrust.principalAccountId,
        ds.OutgoingTrust.principalAccountName,
        ds.OutgoingTrust.principalAccountMode,
        ds.OutgoingTrust.principalId,
        ds.OutgoingTrust.principalName,
        ds.OutgoingTrust.policyType,
        ds.OutgoingTrust.blastRisk,
    )
def list_trivial_fields_OutgoingTrustEdge(ds: DSLSchema):
    """ List all trivial fields of the OutgoingTrustEdge type """
    return (
    )
def list_trivial_fields_OutgoingTrustsConnection(ds: DSLSchema):
    """ List all trivial fields of the OutgoingTrustsConnection type """
    return (
    )
def list_trivial_fields_KnownLocationEdge(ds: DSLSchema):
    """ List all trivial fields of the KnownLocationEdge type """
    return (
    )
def list_trivial_fields_KnownDeviceEdge(ds: DSLSchema):
    """ List all trivial fields of the KnownDeviceEdge type """
    return (
    )
def list_trivial_fields_StandingPoliciesInfo(ds: DSLSchema):
    """ List all trivial fields of the StandingPoliciesInfo type """
    return (
        ds.StandingPoliciesInfo.totalStandingPolicies,
        ds.StandingPoliciesInfo.totalStandingPoliciesViaLateralMovement,
        ds.StandingPoliciesInfo.totalUnusedPolicies,
    )
def list_trivial_fields_PoliciesGroupedByBlastRiskLevel(ds: DSLSchema):
    """ List all trivial fields of the PoliciesGroupedByBlastRiskLevel type """
    return (
        ds.PoliciesGroupedByBlastRiskLevel.blastRiskLevel,
        ds.PoliciesGroupedByBlastRiskLevel.count,
    )
def list_trivial_fields_IdentityProviderEligibilityDataConnection(ds: DSLSchema):
    """ List all trivial fields of the IdentityProviderEligibilityDataConnection type """
    return (
    )
def list_trivial_fields_IdentityProviderEligibilityDataEdge(ds: DSLSchema):
    """ List all trivial fields of the IdentityProviderEligibilityDataEdge type """
    return (
    )
def list_trivial_fields_IdentityProviderEligibilityPolicyData(ds: DSLSchema):
    """ List all trivial fields of the IdentityProviderEligibilityPolicyData type """
    return (
        ds.IdentityProviderEligibilityPolicyData.policyId,
        ds.IdentityProviderEligibilityPolicyData.policyName,
        ds.IdentityProviderEligibilityPolicyData.policyType,
        ds.IdentityProviderEligibilityPolicyData.blastRisk,
        ds.IdentityProviderEligibilityPolicyData.blastRiskLevel,
        ds.IdentityProviderEligibilityPolicyData.externalId,
    )
def list_trivial_user_fields_IdentityProviderEligibilityPolicyData(ds: DSLSchema):
    """ List trivial fields of the IdentityProviderEligibilityPolicyData type accessible to USER role """
    return (
        ds.IdentityProviderEligibilityPolicyData.policyId,
        ds.IdentityProviderEligibilityPolicyData.policyName,
        ds.IdentityProviderEligibilityPolicyData.policyType,
        ds.IdentityProviderEligibilityPolicyData.blastRisk,
        ds.IdentityProviderEligibilityPolicyData.blastRiskLevel,
        ds.IdentityProviderEligibilityPolicyData.externalId,
    )
def list_trivial_fields_IdentityProviderEligibilityAccountData(ds: DSLSchema):
    """ List all trivial fields of the IdentityProviderEligibilityAccountData type """
    return (
        ds.IdentityProviderEligibilityAccountData.accountId,
        ds.IdentityProviderEligibilityAccountData.accountName,
        ds.IdentityProviderEligibilityAccountData.accountMode,
    )
def list_trivial_user_fields_IdentityProviderEligibilityAccountData(ds: DSLSchema):
    """ List trivial fields of the IdentityProviderEligibilityAccountData type accessible to USER role """
    return (
        ds.IdentityProviderEligibilityAccountData.accountId,
        ds.IdentityProviderEligibilityAccountData.accountName,
        ds.IdentityProviderEligibilityAccountData.accountMode,
    )
def list_trivial_fields_IdentityProviderEligibilityData(ds: DSLSchema):
    """ List all trivial fields of the IdentityProviderEligibilityData type """
    return (
        ds.IdentityProviderEligibilityData.providerId,
        ds.IdentityProviderEligibilityData.providerName,
        ds.IdentityProviderEligibilityData.providerType,
        ds.IdentityProviderEligibilityData.providerCategory,
        ds.IdentityProviderEligibilityData.eligibilityIds,
        ds.IdentityProviderEligibilityData.eligibleAccessType,
        ds.IdentityProviderEligibilityData.scopeType,
        ds.IdentityProviderEligibilityData.status,
    )
def list_trivial_user_fields_IdentityProviderEligibilityData(ds: DSLSchema):
    """ List trivial fields of the IdentityProviderEligibilityData type accessible to USER role """
    return (
        ds.IdentityProviderEligibilityData.providerId,
        ds.IdentityProviderEligibilityData.providerName,
        ds.IdentityProviderEligibilityData.providerType,
        ds.IdentityProviderEligibilityData.providerCategory,
        ds.IdentityProviderEligibilityData.eligibilityIds,
        ds.IdentityProviderEligibilityData.eligibleAccessType,
        ds.IdentityProviderEligibilityData.scopeType,
        ds.IdentityProviderEligibilityData.status,
    )
def list_trivial_fields_EligibleUsersConnection(ds: DSLSchema):
    """ List all trivial fields of the EligibleUsersConnection type """
    return (
    )
def list_trivial_fields_EligibleUsersEdge(ds: DSLSchema):
    """ List all trivial fields of the EligibleUsersEdge type """
    return (
    )
def list_trivial_fields_AccessRequestBundleData(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestBundleData type """
    return (
        ds.AccessRequestBundleData.id,
        ds.AccessRequestBundleData.name,
    )
def list_trivial_user_fields_AccessRequestBundleData(ds: DSLSchema):
    """ List trivial fields of the AccessRequestBundleData type accessible to USER role """
    return (
        ds.AccessRequestBundleData.id,
        ds.AccessRequestBundleData.name,
    )
def list_trivial_fields_AccessRequestBundleAccessItemConnection(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestBundleAccessItemConnection type """
    return (
    )
def list_trivial_fields_AccessRequestBundleAccessItemEdge(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestBundleAccessItemEdge type """
    return (
    )
def list_trivial_fields_AccessRequestBundleAccessItemNode(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestBundleAccessItemNode type """
    return (
        ds.AccessRequestBundleAccessItemNode.accessType,
        ds.AccessRequestBundleAccessItemNode.accessItemStatus,
    )
def list_trivial_user_fields_AccessRequestBundleAccessItemNode(ds: DSLSchema):
    """ List trivial fields of the AccessRequestBundleAccessItemNode type accessible to USER role """
    return (
        ds.AccessRequestBundleAccessItemNode.accessType,
        ds.AccessRequestBundleAccessItemNode.accessItemStatus,
    )
def list_trivial_fields_AccessRequestBundleRoleAccessData(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestBundleRoleAccessData type """
    return (
        ds.AccessRequestBundleRoleAccessData.scopeType,
    )
def list_trivial_user_fields_AccessRequestBundleRoleAccessData(ds: DSLSchema):
    """ List trivial fields of the AccessRequestBundleRoleAccessData type accessible to USER role """
    return (
        ds.AccessRequestBundleRoleAccessData.scopeType,
    )
def list_trivial_fields_AccessRequestBundleGroupAccessData(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestBundleGroupAccessData type """
    return (
        ds.AccessRequestBundleGroupAccessData.scopeType,
    )
def list_trivial_user_fields_AccessRequestBundleGroupAccessData(ds: DSLSchema):
    """ List trivial fields of the AccessRequestBundleGroupAccessData type accessible to USER role """
    return (
        ds.AccessRequestBundleGroupAccessData.scopeType,
    )
def list_trivial_fields_AccessRequestBundleResourceSetAccessData(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestBundleResourceSetAccessData type """
    return (
        ds.AccessRequestBundleResourceSetAccessData.scopeType,
    )
def list_trivial_user_fields_AccessRequestBundleResourceSetAccessData(ds: DSLSchema):
    """ List trivial fields of the AccessRequestBundleResourceSetAccessData type accessible to USER role """
    return (
        ds.AccessRequestBundleResourceSetAccessData.scopeType,
    )
def list_trivial_fields_AccessRequestBundleProviderAccessData(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestBundleProviderAccessData type """
    return (
        ds.AccessRequestBundleProviderAccessData.providerId,
    )
def list_trivial_user_fields_AccessRequestBundleProviderAccessData(ds: DSLSchema):
    """ List trivial fields of the AccessRequestBundleProviderAccessData type accessible to USER role """
    return (
        ds.AccessRequestBundleProviderAccessData.providerId,
    )
def list_trivial_fields_UserGroupEligibilityAssignmentData(ds: DSLSchema):
    """ List all trivial fields of the UserGroupEligibilityAssignmentData type """
    return (
        ds.UserGroupEligibilityAssignmentData.assignmentType,
        ds.UserGroupEligibilityAssignmentData.isAndromedaManaged,
    )
def list_trivial_user_fields_UserGroupEligibilityAssignmentData(ds: DSLSchema):
    """ List trivial fields of the UserGroupEligibilityAssignmentData type accessible to USER role """
    return (
        ds.UserGroupEligibilityAssignmentData.assignmentType,
        ds.UserGroupEligibilityAssignmentData.isAndromedaManaged,
    )
def list_trivial_fields_IdentityResourceEligibilityData(ds: DSLSchema):
    """ List all trivial fields of the IdentityResourceEligibilityData type """
    return (
    )
def list_trivial_fields_IdentityResourceEligibilityConnection(ds: DSLSchema):
    """ List all trivial fields of the IdentityResourceEligibilityConnection type """
    return (
    )
def list_trivial_fields_IdentityResourceEligibilityEdge(ds: DSLSchema):
    """ List all trivial fields of the IdentityResourceEligibilityEdge type """
    return (
    )
def list_trivial_fields_IdentityResourceEligibilityNode(ds: DSLSchema):
    """ List all trivial fields of the IdentityResourceEligibilityNode type """
    return (
        ds.IdentityResourceEligibilityNode.serviceType,
        ds.IdentityResourceEligibilityNode.allResources,
        ds.IdentityResourceEligibilityNode.eligibilityIds,
    )
def list_trivial_user_fields_IdentityResourceEligibilityNode(ds: DSLSchema):
    """ List trivial fields of the IdentityResourceEligibilityNode type accessible to USER role """
    return (
        ds.IdentityResourceEligibilityNode.serviceType,
        ds.IdentityResourceEligibilityNode.allResources,
        ds.IdentityResourceEligibilityNode.eligibilityIds,
    )
def list_trivial_fields_IdentityEligibleProvidersConnection(ds: DSLSchema):
    """ List all trivial fields of the IdentityEligibleProvidersConnection type """
    return (
    )
def list_trivial_fields_IdentityEligibleProvidersEdge(ds: DSLSchema):
    """ List all trivial fields of the IdentityEligibleProvidersEdge type """
    return (
    )
def list_trivial_fields_IdentityEligibleServicesConnection(ds: DSLSchema):
    """ List all trivial fields of the IdentityEligibleServicesConnection type """
    return (
    )
def list_trivial_fields_IdentityEligibleServicesEdge(ds: DSLSchema):
    """ List all trivial fields of the IdentityEligibleServicesEdge type """
    return (
    )
def list_trivial_fields_IdentityEligibleServiceData(ds: DSLSchema):
    """ List all trivial fields of the IdentityEligibleServiceData type """
    return (
        ds.IdentityEligibleServiceData.serviceType,
        ds.IdentityEligibleServiceData.allResources,
        ds.IdentityEligibleServiceData.scopeId,
    )
def list_trivial_user_fields_IdentityEligibleServiceData(ds: DSLSchema):
    """ List trivial fields of the IdentityEligibleServiceData type accessible to USER role """
    return (
        ds.IdentityEligibleServiceData.serviceType,
        ds.IdentityEligibleServiceData.allResources,
        ds.IdentityEligibleServiceData.scopeId,
    )
def list_trivial_fields_IdentityEligibleResourcesConnection(ds: DSLSchema):
    """ List all trivial fields of the IdentityEligibleResourcesConnection type """
    return (
    )
def list_trivial_fields_IdentityEligibleResourcesEdge(ds: DSLSchema):
    """ List all trivial fields of the IdentityEligibleResourcesEdge type """
    return (
    )
def list_trivial_fields_IdentityEligibleResourceNode(ds: DSLSchema):
    """ List all trivial fields of the IdentityEligibleResourceNode type """
    return (
        ds.IdentityEligibleResourceNode.serviceType,
        ds.IdentityEligibleResourceNode.allResources,
        ds.IdentityEligibleResourceNode.resourceId,
        ds.IdentityEligibleResourceNode.scopeId,
    )
def list_trivial_user_fields_IdentityEligibleResourceNode(ds: DSLSchema):
    """ List trivial fields of the IdentityEligibleResourceNode type accessible to USER role """
    return (
        ds.IdentityEligibleResourceNode.serviceType,
        ds.IdentityEligibleResourceNode.allResources,
        ds.IdentityEligibleResourceNode.resourceId,
        ds.IdentityEligibleResourceNode.scopeId,
    )
def list_trivial_fields_EligibleResourceRolesConnection(ds: DSLSchema):
    """ List all trivial fields of the EligibleResourceRolesConnection type """
    return (
    )
def list_trivial_fields_EligibleResourceRolesEdge(ds: DSLSchema):
    """ List all trivial fields of the EligibleResourceRolesEdge type """
    return (
    )
def list_trivial_fields_IdentityProviderAssignmentData(ds: DSLSchema):
    """ List all trivial fields of the IdentityProviderAssignmentData type """
    return (
        ds.IdentityProviderAssignmentData.assignmentType,
        ds.IdentityProviderAssignmentData.accessRequestId,
        ds.IdentityProviderAssignmentData.isAndromedaManaged,
        ds.IdentityProviderAssignmentData.status,
        ds.IdentityProviderAssignmentData.isDirectBinding,
    )
def list_trivial_user_fields_IdentityProviderAssignmentData(ds: DSLSchema):
    """ List trivial fields of the IdentityProviderAssignmentData type accessible to USER role """
    return (
        ds.IdentityProviderAssignmentData.assignmentType,
        ds.IdentityProviderAssignmentData.accessRequestId,
        ds.IdentityProviderAssignmentData.isAndromedaManaged,
    )
def list_trivial_fields_IdentityResolvedAssignmentsData(ds: DSLSchema):
    """ List all trivial fields of the IdentityResolvedAssignmentsData type """
    return (
    )
def list_trivial_fields_IdentityResolvedAssignmentsEdge(ds: DSLSchema):
    """ List all trivial fields of the IdentityResolvedAssignmentsEdge type """
    return (
    )
def list_trivial_fields_IdentityResolvedAssignmentsConnection(ds: DSLSchema):
    """ List all trivial fields of the IdentityResolvedAssignmentsConnection type """
    return (
    )
def list_trivial_fields_FolderConnection(ds: DSLSchema):
    """ List all trivial fields of the FolderConnection type """
    return (
    )
def list_trivial_fields_FolderEdge(ds: DSLSchema):
    """ List all trivial fields of the FolderEdge type """
    return (
    )
def list_trivial_fields_Folder(ds: DSLSchema):
    """ List all trivial fields of the Folder type """
    return (
        ds.Folder.id,
        ds.Folder.name,
        ds.Folder.externalId,
        ds.Folder.originCreatedAt,
        ds.Folder.originUpdatedAt,
    )
def list_trivial_fields_Population(ds: DSLSchema):
    """ List all trivial fields of the Population type """
    return (
        ds.Population.id,
        ds.Population.name,
        ds.Population.externalId,
        ds.Population.description,
        ds.Population.label,
        ds.Population.createdAt,
        ds.Population.lastUpdatedAt,
    )
def list_trivial_fields_PopulationEdge(ds: DSLSchema):
    """ List all trivial fields of the PopulationEdge type """
    return (
    )
def list_trivial_fields_PopulationConnection(ds: DSLSchema):
    """ List all trivial fields of the PopulationConnection type """
    return (
    )
def list_trivial_fields_AccessReviewerCampaignsConnection(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewerCampaignsConnection type """
    return (
    )
def list_trivial_fields_AccessReviewerCampaignEdge(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewerCampaignEdge type """
    return (
        ds.AccessReviewerCampaignEdge.node,
        ds.AccessReviewerCampaignEdge.reviewerCampaignData,
    )
def list_trivial_user_fields_AccessReviewerCampaignEdge(ds: DSLSchema):
    """ List trivial fields of the AccessReviewerCampaignEdge type accessible to USER role """
    return (
        ds.AccessReviewerCampaignEdge.node,
        ds.AccessReviewerCampaignEdge.reviewerCampaignData,
    )
def list_trivial_fields_AccessReviewerSetConnection(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewerSetConnection type """
    return (
    )
def list_trivial_fields_AccessReviewerSetEdge(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewerSetEdge type """
    return (
        ds.AccessReviewerSetEdge.node,
    )
def list_trivial_user_fields_AccessReviewerSetEdge(ds: DSLSchema):
    """ List trivial fields of the AccessReviewerSetEdge type accessible to USER role """
    return (
        ds.AccessReviewerSetEdge.node,
    )
def list_trivial_fields_AccessReviewerPerCampaignDataEdge(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewerPerCampaignDataEdge type """
    return (
        ds.AccessReviewerPerCampaignDataEdge.node,
        ds.AccessReviewerPerCampaignDataEdge.reviewerPerCampaignData,
    )
def list_trivial_user_fields_AccessReviewerPerCampaignDataEdge(ds: DSLSchema):
    """ List trivial fields of the AccessReviewerPerCampaignDataEdge type accessible to USER role """
    return (
        ds.AccessReviewerPerCampaignDataEdge.node,
        ds.AccessReviewerPerCampaignDataEdge.reviewerPerCampaignData,
    )
def list_trivial_fields_AccessReviewerPerCampaignDataConnection(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewerPerCampaignDataConnection type """
    return (
    )
def list_trivial_fields_AccessReviewerData(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewerData type """
    return (
    )
def list_trivial_fields_NhiKeyRotationReviewerData(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationReviewerData type """
    return (
    )
def list_trivial_fields_AccessReviewerReviewsSummary(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewerReviewsSummary type """
    return (
    )
def list_trivial_fields_ProviderAssignmentData(ds: DSLSchema):
    """ List all trivial fields of the ProviderAssignmentData type """
    return (
        ds.ProviderAssignmentData.assignmentType,
        ds.ProviderAssignmentData.accessRequestId,
        ds.ProviderAssignmentData.isAndromedaManaged,
        ds.ProviderAssignmentData.policyAssignmentType,
        ds.ProviderAssignmentData.isDirectBinding,
        ds.ProviderAssignmentData.isCrossScope,
        ds.ProviderAssignmentData.configuredPrincipalAccountId,
        ds.ProviderAssignmentData.updatedAt,
        ds.ProviderAssignmentData.originUpdatedAt,
        ds.ProviderAssignmentData.originCreatedAt,
    )
def list_trivial_user_fields_ProviderAssignmentData(ds: DSLSchema):
    """ List trivial fields of the ProviderAssignmentData type accessible to USER role """
    return (
        ds.ProviderAssignmentData.assignmentType,
        ds.ProviderAssignmentData.accessRequestId,
        ds.ProviderAssignmentData.isAndromedaManaged,
        ds.ProviderAssignmentData.policyAssignmentType,
        ds.ProviderAssignmentData.isDirectBinding,
        ds.ProviderAssignmentData.isCrossScope,
        ds.ProviderAssignmentData.configuredPrincipalAccountId,
        ds.ProviderAssignmentData.updatedAt,
        ds.ProviderAssignmentData.originUpdatedAt,
        ds.ProviderAssignmentData.originCreatedAt,
    )
def list_trivial_fields_ProviderAssignmentDataEdge(ds: DSLSchema):
    """ List all trivial fields of the ProviderAssignmentDataEdge type """
    return (
        ds.ProviderAssignmentDataEdge.cursor,
    )
def list_trivial_fields_ProviderAssignmentDataConnection(ds: DSLSchema):
    """ List all trivial fields of the ProviderAssignmentDataConnection type """
    return (
    )
def list_trivial_fields_CampaignOwnersData(ds: DSLSchema):
    """ List all trivial fields of the CampaignOwnersData type """
    return (
    )
def list_trivial_fields_LogoData(ds: DSLSchema):
    """ List all trivial fields of the LogoData type """
    return (
        ds.LogoData.url,
        ds.LogoData.httpContentType,
    )
def list_trivial_user_fields_LogoData(ds: DSLSchema):
    """ List trivial fields of the LogoData type accessible to USER role """
    return (
        ds.LogoData.url,
    )
def list_trivial_fields_GroupedByAccessLevelType(ds: DSLSchema):
    """ List all trivial fields of the GroupedByAccessLevelType type """
    return (
        ds.GroupedByAccessLevelType.accessType,
        ds.GroupedByAccessLevelType.count,
    )
def list_trivial_user_fields_GroupedByAccessLevelType(ds: DSLSchema):
    """ List trivial fields of the GroupedByAccessLevelType type accessible to USER role """
    return (
        ds.GroupedByAccessLevelType.accessType,
        ds.GroupedByAccessLevelType.count,
    )
def list_trivial_fields_EligibilityDetailsSummary(ds: DSLSchema):
    """ List all trivial fields of the EligibilityDetailsSummary type """
    return (
    )
def list_trivial_fields_UserScopeRoleData(ds: DSLSchema):
    """ List all trivial fields of the UserScopeRoleData type """
    return (
        ds.UserScopeRoleData.userId,
        ds.UserScopeRoleData.scopeId,
        ds.UserScopeRoleData.roleId,
        ds.UserScopeRoleData.roleName,
        ds.UserScopeRoleData.roleType,
        ds.UserScopeRoleData.accountId,
        ds.UserScopeRoleData.blastRisk,
        ds.UserScopeRoleData.blastRiskLevel,
        ds.UserScopeRoleData.roleTrustDocument,
        ds.UserScopeRoleData.hasAdminPrivileges,
        ds.UserScopeRoleData.highRiskFrequentlyUsedPermissionsCount,
        ds.UserScopeRoleData.highRiskInfrequentlyUsedPermissionsCount,
        ds.UserScopeRoleData.highRiskUnusedPermissionsCount,
        ds.UserScopeRoleData.lowRiskFrequentlyUsedPermissionsCount,
        ds.UserScopeRoleData.lowRiskInfrequentlyUsedPermissionsCount,
        ds.UserScopeRoleData.lowRiskUnusedPermissionsCount,
        ds.UserScopeRoleData.untrackedPermissionsCount,
        ds.UserScopeRoleData.excessivePrivilegeScore,
        ds.UserScopeRoleData.unusedPermissionsPercentage,
        ds.UserScopeRoleData.isEpsComputed,
    )
def list_trivial_user_fields_UserScopeRoleData(ds: DSLSchema):
    """ List trivial fields of the UserScopeRoleData type accessible to USER role """
    return (
        ds.UserScopeRoleData.roleId,
        ds.UserScopeRoleData.roleName,
        ds.UserScopeRoleData.roleType,
        ds.UserScopeRoleData.blastRisk,
        ds.UserScopeRoleData.roleTrustDocument,
        ds.UserScopeRoleData.highRiskFrequentlyUsedPermissionsCount,
        ds.UserScopeRoleData.highRiskInfrequentlyUsedPermissionsCount,
        ds.UserScopeRoleData.highRiskUnusedPermissionsCount,
        ds.UserScopeRoleData.lowRiskFrequentlyUsedPermissionsCount,
        ds.UserScopeRoleData.lowRiskInfrequentlyUsedPermissionsCount,
        ds.UserScopeRoleData.lowRiskUnusedPermissionsCount,
        ds.UserScopeRoleData.untrackedPermissionsCount,
        ds.UserScopeRoleData.excessivePrivilegeScore,
        ds.UserScopeRoleData.isEpsComputed,
    )
def list_trivial_fields_ProviderGroupsSummary(ds: DSLSchema):
    """ List all trivial fields of the ProviderGroupsSummary type """
    return (
        ds.ProviderGroupsSummary.totalGroupsCount,
        ds.ProviderGroupsSummary.localGroupsCount,
        ds.ProviderGroupsSummary.syncGroupsCount,
        ds.ProviderGroupsSummary.duplicateNameGroupsCount,
    )
def list_trivial_fields_GroupOwnershipSummary(ds: DSLSchema):
    """ List all trivial fields of the GroupOwnershipSummary type """
    return (
        ds.GroupOwnershipSummary.significance,
        ds.GroupOwnershipSummary.count,
    )
def list_trivial_fields_ProviderGroupNestingSummary(ds: DSLSchema):
    """ List all trivial fields of the ProviderGroupNestingSummary type """
    return (
        ds.ProviderGroupNestingSummary.groupAsMemberCount,
    )
def list_trivial_fields_GroupsGroupedBySignificance(ds: DSLSchema):
    """ List all trivial fields of the GroupsGroupedBySignificance type """
    return (
        ds.GroupsGroupedBySignificance.significance,
        ds.GroupsGroupedBySignificance.count,
    )
def list_trivial_fields_GroupsGroupedByType(ds: DSLSchema):
    """ List all trivial fields of the GroupsGroupedByType type """
    return (
        ds.GroupsGroupedByType.groupType,
        ds.GroupsGroupedByType.count,
    )
def list_trivial_fields_GroupInsights(ds: DSLSchema):
    """ List all trivial fields of the GroupInsights type """
    return (
        ds.GroupInsights.type,
        ds.GroupInsights.category,
        ds.GroupInsights.isAccepted,
    )
def list_trivial_user_fields_GroupInsights(ds: DSLSchema):
    """ List trivial fields of the GroupInsights type accessible to USER role """
    return (
        ds.GroupInsights.type,
    )
def list_trivial_fields_Bucket(ds: DSLSchema):
    """ List all trivial fields of the Bucket type """
    return (
        ds.Bucket.rangeLabel,
        ds.Bucket.lowerBound,
        ds.Bucket.upperBound,
        ds.Bucket.count,
        ds.Bucket.percentage,
    )
def list_trivial_user_fields_Bucket(ds: DSLSchema):
    """ List trivial fields of the Bucket type accessible to USER role """
    return (
        ds.Bucket.rangeLabel,
        ds.Bucket.lowerBound,
        ds.Bucket.upperBound,
        ds.Bucket.count,
        ds.Bucket.percentage,
    )
def list_trivial_fields_GroupsMetadataBucketSummaryData(ds: DSLSchema):
    """ List all trivial fields of the GroupsMetadataBucketSummaryData type """
    return (
        ds.GroupsMetadataBucketSummaryData.metadata,
    )
def list_trivial_fields_GroupsMetadataBucketSummary(ds: DSLSchema):
    """ List all trivial fields of the GroupsMetadataBucketSummary type """
    return (
        ds.GroupsMetadataBucketSummary.totalGroups,
    )
def list_trivial_fields_PolicyMetadataBucketSummaryData(ds: DSLSchema):
    """ List all trivial fields of the PolicyMetadataBucketSummaryData type """
    return (
        ds.PolicyMetadataBucketSummaryData.metadata,
    )
def list_trivial_fields_PolicyMetadataBucketSummary(ds: DSLSchema):
    """ List all trivial fields of the PolicyMetadataBucketSummary type """
    return (
        ds.PolicyMetadataBucketSummary.totalPolicies,
    )
def list_trivial_fields_AccountPolicyRecommendation(ds: DSLSchema):
    """ List all trivial fields of the AccountPolicyRecommendation type """
    return (
        ds.AccountPolicyRecommendation.jsonData,
        ds.AccountPolicyRecommendation.blastRisk,
        ds.AccountPolicyRecommendation.blastRiskLevel,
        ds.AccountPolicyRecommendation.recommendedPolicyName,
        ds.AccountPolicyRecommendation.providerPolicyType,
        ds.AccountPolicyRecommendation.responseType,
    )
def list_trivial_user_fields_AccountPolicyRecommendation(ds: DSLSchema):
    """ List trivial fields of the AccountPolicyRecommendation type accessible to USER role """
    return (
        ds.AccountPolicyRecommendation.jsonData,
        ds.AccountPolicyRecommendation.blastRisk,
        ds.AccountPolicyRecommendation.responseType,
    )
def list_trivial_fields_GroupSummary(ds: DSLSchema):
    """ List all trivial fields of the GroupSummary type """
    return (
        ds.GroupSummary.totalGroupsCount,
        ds.GroupSummary.providerWithGroupsCount,
        ds.GroupSummary.providerWithSourceSyncGroupsCount,
        ds.GroupSummary.providerWithDestinationSyncGroupsCount,
        ds.GroupSummary.uniqueGroupCount,
    )
def list_trivial_fields_GroupSyncSummary(ds: DSLSchema):
    """ List all trivial fields of the GroupSyncSummary type """
    return (
        ds.GroupSyncSummary.syncType,
        ds.GroupSyncSummary.count,
    )
def list_trivial_fields_GroupNestingSummary(ds: DSLSchema):
    """ List all trivial fields of the GroupNestingSummary type """
    return (
        ds.GroupNestingSummary.groupAsMemberCount,
    )
def list_trivial_fields_GroupMembershipSummary(ds: DSLSchema):
    """ List all trivial fields of the GroupMembershipSummary type """
    return (
        ds.GroupMembershipSummary.count,
        ds.GroupMembershipSummary.label,
    )
def list_trivial_fields_GroupMembershipType(ds: DSLSchema):
    """ List all trivial fields of the GroupMembershipType type """
    return (
        ds.GroupMembershipType.type,
        ds.GroupMembershipType.isMember,
    )
def list_trivial_fields_RulesAppliedConnection(ds: DSLSchema):
    """ List all trivial fields of the RulesAppliedConnection type """
    return (
    )
def list_trivial_fields_RulesAppliedEdge(ds: DSLSchema):
    """ List all trivial fields of the RulesAppliedEdge type """
    return (
    )
def list_trivial_fields_RulesApplied(ds: DSLSchema):
    """ List all trivial fields of the RulesApplied type """
    return (
        ds.RulesApplied.ruleId,
        ds.RulesApplied.ruleName,
        ds.RulesApplied.ruleDescription,
        ds.RulesApplied.ruleSubType,
        ds.RulesApplied.rule,
    )
def list_trivial_fields_IdentityGroupedByDomain(ds: DSLSchema):
    """ List all trivial fields of the IdentityGroupedByDomain type """
    return (
        ds.IdentityGroupedByDomain.domain,
        ds.IdentityGroupedByDomain.count,
    )
def list_trivial_fields_OwnersConnection(ds: DSLSchema):
    """ List all trivial fields of the OwnersConnection type """
    return (
    )
def list_trivial_fields_OwnersEdge(ds: DSLSchema):
    """ List all trivial fields of the OwnersEdge type """
    return (
    )
def list_trivial_fields_Owners(ds: DSLSchema):
    """ List all trivial fields of the Owners type """
    return (
        ds.Owners.isAutoAssigned,
        ds.Owners.isAndromedaConfigured,
    )
def list_trivial_fields_CustodiansConnection(ds: DSLSchema):
    """ List all trivial fields of the CustodiansConnection type """
    return (
    )
def list_trivial_fields_CustodiansEdge(ds: DSLSchema):
    """ List all trivial fields of the CustodiansEdge type """
    return (
    )
def list_trivial_fields_Custodians(ds: DSLSchema):
    """ List all trivial fields of the Custodians type """
    return (
    )
def list_trivial_fields_SuggestedOwnersConnection(ds: DSLSchema):
    """ List all trivial fields of the SuggestedOwnersConnection type """
    return (
    )
def list_trivial_fields_SuggestedOwnersEdge(ds: DSLSchema):
    """ List all trivial fields of the SuggestedOwnersEdge type """
    return (
    )
def list_trivial_fields_SuggestedOwners(ds: DSLSchema):
    """ List all trivial fields of the SuggestedOwners type """
    return (
        ds.SuggestedOwners.identityId,
    )
def list_trivial_fields_RejectedSuggestedOwnersConnection(ds: DSLSchema):
    """ List all trivial fields of the RejectedSuggestedOwnersConnection type """
    return (
    )
def list_trivial_fields_RejectedSuggestedOwnersEdge(ds: DSLSchema):
    """ List all trivial fields of the RejectedSuggestedOwnersEdge type """
    return (
    )
def list_trivial_fields_RejectedSuggestedOwner(ds: DSLSchema):
    """ List all trivial fields of the RejectedSuggestedOwner type """
    return (
        ds.RejectedSuggestedOwner.identityId,
        ds.RejectedSuggestedOwner.rejectionTimestamp,
    )
def list_trivial_fields_AcceptedSignificancesConnection(ds: DSLSchema):
    """ List all trivial fields of the AcceptedSignificancesConnection type """
    return (
    )
def list_trivial_fields_AcceptedSignificanceEdge(ds: DSLSchema):
    """ List all trivial fields of the AcceptedSignificanceEdge type """
    return (
    )

# End of file: andromeda/nonpublic/graph/identity_service.proto

# File: andromeda/nonpublic/graph/scope_tree_service.proto
def list_trivial_fields_ScopeTreeNode(ds: DSLSchema):
    """ List all trivial fields of the ScopeTreeNode type """
    return (
        ds.ScopeTreeNode.id,
        ds.ScopeTreeNode.scopeType,
        ds.ScopeTreeNode.name,
        ds.ScopeTreeNode.hasChildren,
    )
def list_trivial_user_fields_ScopeTreeNode(ds: DSLSchema):
    """ List trivial fields of the ScopeTreeNode type accessible to USER role """
    return (
        ds.ScopeTreeNode.id,
        ds.ScopeTreeNode.scopeType,
        ds.ScopeTreeNode.name,
        ds.ScopeTreeNode.hasChildren,
    )
def list_trivial_fields_ScopeTree(ds: DSLSchema):
    """ List all trivial fields of the ScopeTree type """
    return (
    )
def list_trivial_fields_ScopeTreeFlatNode(ds: DSLSchema):
    """ List all trivial fields of the ScopeTreeFlatNode type """
    return (
        ds.ScopeTreeFlatNode.id,
        ds.ScopeTreeFlatNode.scopeType,
        ds.ScopeTreeFlatNode.name,
        ds.ScopeTreeFlatNode.parentScopeId,
        ds.ScopeTreeFlatNode.path,
        ds.ScopeTreeFlatNode.mode,
    )
def list_trivial_user_fields_ScopeTreeFlatNode(ds: DSLSchema):
    """ List trivial fields of the ScopeTreeFlatNode type accessible to USER role """
    return (
        ds.ScopeTreeFlatNode.id,
        ds.ScopeTreeFlatNode.scopeType,
        ds.ScopeTreeFlatNode.name,
        ds.ScopeTreeFlatNode.parentScopeId,
        ds.ScopeTreeFlatNode.path,
        ds.ScopeTreeFlatNode.mode,
    )
def list_trivial_fields_ScopeTreeFlat(ds: DSLSchema):
    """ List all trivial fields of the ScopeTreeFlat type """
    return (
    )
def list_trivial_fields_ToolApplicationAllowedScopes(ds: DSLSchema):
    """ List all trivial fields of the ToolApplicationAllowedScopes type """
    return (
    )

# End of file: andromeda/nonpublic/graph/scope_tree_service.proto

# File: andromeda/nonpublic/graph/group_anomaly.proto
def list_trivial_fields_GroupMemberOpsInsightData(ds: DSLSchema):
    """ List all trivial fields of the GroupMemberOpsInsightData type """
    return (
        ds.GroupMemberOpsInsightData.type,
        ds.GroupMemberOpsInsightData.category,
        ds.GroupMemberOpsInsightData.isAccepted,
    )
def list_trivial_user_fields_GroupMemberOpsInsightData(ds: DSLSchema):
    """ List trivial fields of the GroupMemberOpsInsightData type accessible to USER role """
    return (
        ds.GroupMemberOpsInsightData.type,
        ds.GroupMemberOpsInsightData.category,
    )
def list_trivial_fields_GroupMemberAnomalyData(ds: DSLSchema):
    """ List all trivial fields of the GroupMemberAnomalyData type """
    return (
        ds.GroupMemberAnomalyData.summary,
        ds.GroupMemberAnomalyData.details,
    )
def list_trivial_fields_GroupUserDetails(ds: DSLSchema):
    """ List all trivial fields of the GroupUserDetails type """
    return (
        ds.GroupUserDetails.userId,
        ds.GroupUserDetails.identityId,
        ds.GroupUserDetails.identityType,
        ds.GroupUserDetails.username,
    )
def list_trivial_fields_GroupIdentityDetails(ds: DSLSchema):
    """ List all trivial fields of the GroupIdentityDetails type """
    return (
        ds.GroupIdentityDetails.identityId,
        ds.GroupIdentityDetails.identityType,
        ds.GroupIdentityDetails.username,
    )
def list_trivial_fields_GroupMemberAnomaly(ds: DSLSchema):
    """ List all trivial fields of the GroupMemberAnomaly type """
    return (
    )
def list_trivial_fields_AnchorPathData(ds: DSLSchema):
    """ List all trivial fields of the AnchorPathData type """
    return (
        ds.AnchorPathData.username,
        ds.AnchorPathData.direction,
        ds.AnchorPathData.isMember,
        ds.AnchorPathData.role,
    )
def list_trivial_fields_GroupMemberAnomalyDimensions(ds: DSLSchema):
    """ List all trivial fields of the GroupMemberAnomalyDimensions type """
    return (
        ds.GroupMemberAnomalyDimensions.dimensionType,
        ds.GroupMemberAnomalyDimensions.resolvedValue,
        ds.GroupMemberAnomalyDimensions.configuredValue,
    )
def list_trivial_fields_GroupMemberAnomalyBaselineData(ds: DSLSchema):
    """ List all trivial fields of the GroupMemberAnomalyBaselineData type """
    return (
        ds.GroupMemberAnomalyBaselineData.clusterSize,
    )
def list_trivial_fields_GroupByDimension(ds: DSLSchema):
    """ List all trivial fields of the GroupByDimension type """
    return (
        ds.GroupByDimension.dimensionType,
    )
def list_trivial_fields_DimensionValuesNCount(ds: DSLSchema):
    """ List all trivial fields of the DimensionValuesNCount type """
    return (
        ds.DimensionValuesNCount.resolvedValue,
        ds.DimensionValuesNCount.count,
    )
def list_trivial_fields_DimensionResolvedValue(ds: DSLSchema):
    """ List all trivial fields of the DimensionResolvedValue type """
    return (
        ds.DimensionResolvedValue.value,
        ds.DimensionResolvedValue.count,
    )
def list_trivial_fields_GroupUnusedData(ds: DSLSchema):
    """ List all trivial fields of the GroupUnusedData type """
    return (
        ds.GroupUnusedData.staleDays,
        ds.GroupUnusedData.activeMemberCount,
    )
def list_trivial_fields_OverlappingGroup(ds: DSLSchema):
    """ List all trivial fields of the OverlappingGroup type """
    return (
        ds.OverlappingGroup.groupName,
        ds.OverlappingGroup.lastModifiedDaysAgo,
        ds.OverlappingGroup.activeMemberCount,
        ds.OverlappingGroup.sharedMemberCount,
        ds.OverlappingGroup.nonSharedMemberCount,
        ds.OverlappingGroup.memberOverlapPercent,
    )
def list_trivial_fields_GroupMemberSubset(ds: DSLSchema):
    """ List all trivial fields of the GroupMemberSubset type """
    return (
    )

# End of file: andromeda/nonpublic/graph/group_anomaly.proto

# File: andromeda/nonpublic/graph/inventory_resources_trigger_service.proto
def list_trivial_fields_InventoryResourceStatusResponse(ds: DSLSchema):
    """ List all trivial fields of the InventoryResourceStatusResponse type """
    return (
    )
def list_trivial_fields_InventoryResourceStatus(ds: DSLSchema):
    """ List all trivial fields of the InventoryResourceStatus type """
    return (
        ds.InventoryResourceStatus.id,
        ds.InventoryResourceStatus.name,
        ds.InventoryResourceStatus.type,
        ds.InventoryResourceStatus.scope,
        ds.InventoryResourceStatus.tenantId,
        ds.InventoryResourceStatus.providerId,
        ds.InventoryResourceStatus.providerAccountId,
        ds.InventoryResourceStatus.state,
        ds.InventoryResourceStatus.startTime,
        ds.InventoryResourceStatus.endTime,
        ds.InventoryResourceStatus.metadata,
    )

# End of file: andromeda/nonpublic/graph/inventory_resources_trigger_service.proto

# File: andromeda/nonpublic/graph/webhook_registry_service.proto
def list_trivial_fields_WebhookRegistrationConnection(ds: DSLSchema):
    """ List all trivial fields of the WebhookRegistrationConnection type """
    return (
    )
def list_trivial_fields_WebhookRegistrationEdge(ds: DSLSchema):
    """ List all trivial fields of the WebhookRegistrationEdge type """
    return (
    )
def list_trivial_fields_WebhookRegistrationNode(ds: DSLSchema):
    """ List all trivial fields of the WebhookRegistrationNode type """
    return (
        ds.WebhookRegistrationNode.id,
        ds.WebhookRegistrationNode.name,
        ds.WebhookRegistrationNode.type,
        ds.WebhookRegistrationNode.callbackUrl,
        ds.WebhookRegistrationNode.updatedAt,
        ds.WebhookRegistrationNode.status,
    )

# End of file: andromeda/nonpublic/graph/webhook_registry_service.proto

# File: andromeda/nonpublic/graph/tool_application_usage_service.proto
def list_trivial_fields_ToolApplicationToolUsageResponse(ds: DSLSchema):
    """ List all trivial fields of the ToolApplicationToolUsageResponse type """
    return (
    )
def list_trivial_fields_ToolUsage(ds: DSLSchema):
    """ List all trivial fields of the ToolUsage type """
    return (
        ds.ToolUsage.toolName,
        ds.ToolUsage.lastUsed,
        ds.ToolUsage.unused,
        ds.ToolUsage.allowedCount,
        ds.ToolUsage.jitCount,
    )

# End of file: andromeda/nonpublic/graph/tool_application_usage_service.proto

# File: andromeda/nonpublic/graph/permission_set_template_service.proto
def list_trivial_fields_PermissionSetTemplateEdge(ds: DSLSchema):
    """ List all trivial fields of the PermissionSetTemplateEdge type """
    return (
    )
def list_trivial_fields_PermissionSetTemplateConnection(ds: DSLSchema):
    """ List all trivial fields of the PermissionSetTemplateConnection type """
    return (
    )

# End of file: andromeda/nonpublic/graph/permission_set_template_service.proto

# File: andromeda/nonpublic/graph/explorer_view_service.proto
def list_trivial_fields_ExplorerViewConnection(ds: DSLSchema):
    """ List all trivial fields of the ExplorerViewConnection type """
    return (
    )
def list_trivial_fields_ExplorerViewEdge(ds: DSLSchema):
    """ List all trivial fields of the ExplorerViewEdge type """
    return (
    )
def list_trivial_fields_MatchingEntitiesSummary(ds: DSLSchema):
    """ List all trivial fields of the MatchingEntitiesSummary type """
    return (
        ds.MatchingEntitiesSummary.updatedAt,
        ds.MatchingEntitiesSummary.entitiesCount,
        ds.MatchingEntitiesSummary.cacheStatus,
    )
def list_trivial_fields_ExplorerView(ds: DSLSchema):
    """ List all trivial fields of the ExplorerView type """
    return (
        ds.ExplorerView.id,
        ds.ExplorerView.name,
        ds.ExplorerView.type,
        ds.ExplorerView.category,
        ds.ExplorerView.ownerId,
        ds.ExplorerView.gqlFiltersJson,
        ds.ExplorerView.createdAt,
        ds.ExplorerView.updatedAt,
        ds.ExplorerView.description,
        ds.ExplorerView.scopeId,
        ds.ExplorerView.scopeType,
        ds.ExplorerView.isTracked,
        ds.ExplorerView.isCached,
        ds.ExplorerView.cacheStatus,
        ds.ExplorerView.pendingRemediationReviewsCount,
        ds.ExplorerView.insightTags,
    )

# End of file: andromeda/nonpublic/graph/explorer_view_service.proto

# File: andromeda/nonpublic/graph/favorites_service.proto
def list_trivial_fields_FavoriteAccessRequestTemplateConnection(ds: DSLSchema):
    """ List all trivial fields of the FavoriteAccessRequestTemplateConnection type """
    return (
    )
def list_trivial_fields_FavoriteAccessRequestTemplateEdge(ds: DSLSchema):
    """ List all trivial fields of the FavoriteAccessRequestTemplateEdge type """
    return (
    )
def list_trivial_fields_FavoriteAccessRequestTemplate(ds: DSLSchema):
    """ List all trivial fields of the FavoriteAccessRequestTemplate type """
    return (
        ds.FavoriteAccessRequestTemplate.id,
        ds.FavoriteAccessRequestTemplate.name,
        ds.FavoriteAccessRequestTemplate.description,
        ds.FavoriteAccessRequestTemplate.ownerId,
        ds.FavoriteAccessRequestTemplate.requesterUserId,
        ds.FavoriteAccessRequestTemplate.eligibilityId,
        ds.FavoriteAccessRequestTemplate.accessRequestType,
        ds.FavoriteAccessRequestTemplate.tags,
        ds.FavoriteAccessRequestTemplate.providerId,
        ds.FavoriteAccessRequestTemplate.scopeName,
        ds.FavoriteAccessRequestTemplate.scopeType,
        ds.FavoriteAccessRequestTemplate.scopeId,
        ds.FavoriteAccessRequestTemplate.accountId,
        ds.FavoriteAccessRequestTemplate.assignmentType,
        ds.FavoriteAccessRequestTemplate.accessRequestDuration,
        ds.FavoriteAccessRequestTemplate.accessRequestDescription,
    )
def list_trivial_user_fields_FavoriteAccessRequestTemplate(ds: DSLSchema):
    """ List trivial fields of the FavoriteAccessRequestTemplate type accessible to USER role """
    return (
        ds.FavoriteAccessRequestTemplate.id,
        ds.FavoriteAccessRequestTemplate.name,
        ds.FavoriteAccessRequestTemplate.description,
        ds.FavoriteAccessRequestTemplate.requesterUserId,
        ds.FavoriteAccessRequestTemplate.eligibilityId,
        ds.FavoriteAccessRequestTemplate.accessRequestType,
        ds.FavoriteAccessRequestTemplate.tags,
        ds.FavoriteAccessRequestTemplate.providerId,
        ds.FavoriteAccessRequestTemplate.scopeName,
        ds.FavoriteAccessRequestTemplate.scopeType,
        ds.FavoriteAccessRequestTemplate.scopeId,
        ds.FavoriteAccessRequestTemplate.accountId,
        ds.FavoriteAccessRequestTemplate.assignmentType,
        ds.FavoriteAccessRequestTemplate.accessRequestDuration,
        ds.FavoriteAccessRequestTemplate.accessRequestDescription,
    )
def list_trivial_fields_Favorites(ds: DSLSchema):
    """ List all trivial fields of the Favorites type """
    return (
    )

# End of file: andromeda/nonpublic/graph/favorites_service.proto

# File: andromeda/nonpublic/graph/cohort_analysis_service.proto
def list_trivial_fields_CohortAnalysis(ds: DSLSchema):
    """ List all trivial fields of the CohortAnalysis type """
    return (
    )
def list_trivial_fields_IdentityCohort(ds: DSLSchema):
    """ List all trivial fields of the IdentityCohort type """
    return (
    )
def list_trivial_fields_IdentityCohortResolution(ds: DSLSchema):
    """ List all trivial fields of the IdentityCohortResolution type """
    return (
        ds.IdentityCohortResolution.requested,
        ds.IdentityCohortResolution.found,
        ds.IdentityCohortResolution.notFoundIds,
    )
def list_trivial_fields_IdentityCohortGroups(ds: DSLSchema):
    """ List all trivial fields of the IdentityCohortGroups type """
    return (
        ds.IdentityCohortGroups.identitiesWithNone,
    )
def list_trivial_fields_IdentityCohortGroupBreakdownConnection(ds: DSLSchema):
    """ List all trivial fields of the IdentityCohortGroupBreakdownConnection type """
    return (
    )
def list_trivial_fields_IdentityCohortGroupBreakdownEdge(ds: DSLSchema):
    """ List all trivial fields of the IdentityCohortGroupBreakdownEdge type """
    return (
    )
def list_trivial_fields_IdentityCohortIdentitySet(ds: DSLSchema):
    """ List all trivial fields of the IdentityCohortIdentitySet type """
    return (
        ds.IdentityCohortIdentitySet.count,
        ds.IdentityCohortIdentitySet.identityIds,
    )

# End of file: andromeda/nonpublic/graph/cohort_analysis_service.proto

# File: andromeda/nonpublic/graph/campaign_service.proto
def list_trivial_fields_CampaignGraphSnapshotEnvelope(ds: DSLSchema):
    """ List all trivial fields of the CampaignGraphSnapshotEnvelope type """
    return (
        ds.CampaignGraphSnapshotEnvelope.snapshotSource,
        ds.CampaignGraphSnapshotEnvelope.capturedAt,
        ds.CampaignGraphSnapshotEnvelope.payload,
    )
def list_trivial_user_fields_CampaignGraphSnapshotEnvelope(ds: DSLSchema):
    """ List trivial fields of the CampaignGraphSnapshotEnvelope type accessible to USER role """
    return (
        ds.CampaignGraphSnapshotEnvelope.snapshotSource,
        ds.CampaignGraphSnapshotEnvelope.capturedAt,
        ds.CampaignGraphSnapshotEnvelope.payload,
    )
def list_trivial_fields_CampaignsConnection(ds: DSLSchema):
    """ List all trivial fields of the CampaignsConnection type """
    return (
        ds.CampaignsConnection.campaignIds,
    )
def list_trivial_fields_CampaignEdge(ds: DSLSchema):
    """ List all trivial fields of the CampaignEdge type """
    return (
    )
def list_trivial_fields_CampaignSummary(ds: DSLSchema):
    """ List all trivial fields of the CampaignSummary type """
    return (
        ds.CampaignSummary.reviewerCount,
        ds.CampaignSummary.reviewsCount,
    )
def list_trivial_user_fields_CampaignSummary(ds: DSLSchema):
    """ List trivial fields of the CampaignSummary type accessible to USER role """
    return (
        ds.CampaignSummary.reviewerCount,
        ds.CampaignSummary.reviewsCount,
    )
def list_trivial_fields_CampaignScopeReviewSummary(ds: DSLSchema):
    """ List all trivial fields of the CampaignScopeReviewSummary type """
    return (
        ds.CampaignScopeReviewSummary.scopeType,
        ds.CampaignScopeReviewSummary.totalCount,
        ds.CampaignScopeReviewSummary.fullyReviewedCount,
        ds.CampaignScopeReviewSummary.signedOffCount,
    )
def list_trivial_user_fields_CampaignScopeReviewSummary(ds: DSLSchema):
    """ List trivial fields of the CampaignScopeReviewSummary type accessible to USER role """
    return (
        ds.CampaignScopeReviewSummary.scopeType,
        ds.CampaignScopeReviewSummary.totalCount,
        ds.CampaignScopeReviewSummary.fullyReviewedCount,
        ds.CampaignScopeReviewSummary.signedOffCount,
    )
def list_trivial_fields_CampaignProviderEdge(ds: DSLSchema):
    """ List all trivial fields of the CampaignProviderEdge type """
    return (
    )
def list_trivial_fields_CampaignProvidersConnection(ds: DSLSchema):
    """ List all trivial fields of the CampaignProvidersConnection type """
    return (
    )
def list_trivial_fields_CampaignAccessReviewColumnConfigItem(ds: DSLSchema):
    """ List all trivial fields of the CampaignAccessReviewColumnConfigItem type """
    return (
        ds.CampaignAccessReviewColumnConfigItem.column,
        ds.CampaignAccessReviewColumnConfigItem.displayName,
    )
def list_trivial_user_fields_CampaignAccessReviewColumnConfigItem(ds: DSLSchema):
    """ List trivial fields of the CampaignAccessReviewColumnConfigItem type accessible to USER role """
    return (
        ds.CampaignAccessReviewColumnConfigItem.column,
        ds.CampaignAccessReviewColumnConfigItem.displayName,
    )
def list_trivial_fields_CampaignStatistics(ds: DSLSchema):
    """ List all trivial fields of the CampaignStatistics type """
    return (
        ds.CampaignStatistics.rolesCount,
        ds.CampaignStatistics.appsCount,
        ds.CampaignStatistics.scopesCount,
        ds.CampaignStatistics.resourcesCount,
        ds.CampaignStatistics.humanIdentitiesCount,
        ds.CampaignStatistics.nonHumanIdentitiesCount,
        ds.CampaignStatistics.agentsCount,
    )
def list_trivial_user_fields_CampaignStatistics(ds: DSLSchema):
    """ List trivial fields of the CampaignStatistics type accessible to USER role """
    return (
        ds.CampaignStatistics.rolesCount,
        ds.CampaignStatistics.appsCount,
        ds.CampaignStatistics.scopesCount,
        ds.CampaignStatistics.resourcesCount,
        ds.CampaignStatistics.humanIdentitiesCount,
        ds.CampaignStatistics.nonHumanIdentitiesCount,
        ds.CampaignStatistics.agentsCount,
    )
def list_trivial_fields_CampaignAccessReviewsColumnConfig(ds: DSLSchema):
    """ List all trivial fields of the CampaignAccessReviewsColumnConfig type """
    return (
    )
def list_trivial_fields_Campaign(ds: DSLSchema):
    """ List all trivial fields of the Campaign type """
    return (
        ds.Campaign.id,
        ds.Campaign.name,
        ds.Campaign.description,
        ds.Campaign.targetCompletionTime,
        ds.Campaign.snapshotCreationTime,
        ds.Campaign.stateTransitionedAt,
        ds.Campaign.nextCampaignScheduledDate,
        ds.Campaign.scheduledStart,
    )
def list_trivial_user_fields_Campaign(ds: DSLSchema):
    """ List trivial fields of the Campaign type accessible to USER role """
    return (
        ds.Campaign.id,
        ds.Campaign.name,
        ds.Campaign.description,
        ds.Campaign.targetCompletionTime,
        ds.Campaign.snapshotCreationTime,
        ds.Campaign.stateTransitionedAt,
        ds.Campaign.scheduledStart,
    )
def list_trivial_fields_CampaignEvent(ds: DSLSchema):
    """ List all trivial fields of the CampaignEvent type """
    return (
        ds.CampaignEvent.eventAt,
        ds.CampaignEvent.event,
        ds.CampaignEvent.prevState,
        ds.CampaignEvent.nextState,
        ds.CampaignEvent.triggeredByIdentityId,
        ds.CampaignEvent.triggeredByIdentityUsername,
        ds.CampaignEvent.reason,
    )
def list_trivial_user_fields_CampaignEvent(ds: DSLSchema):
    """ List trivial fields of the CampaignEvent type accessible to USER role """
    return (
        ds.CampaignEvent.eventAt,
        ds.CampaignEvent.event,
        ds.CampaignEvent.prevState,
        ds.CampaignEvent.nextState,
    )
def list_trivial_fields_CampaignReviewersConnection(ds: DSLSchema):
    """ List all trivial fields of the CampaignReviewersConnection type """
    return (
    )
def list_trivial_fields_CampaignReviewerEdge(ds: DSLSchema):
    """ List all trivial fields of the CampaignReviewerEdge type """
    return (
    )
def list_trivial_fields_AccessReviewerCampaignSummary(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewerCampaignSummary type """
    return (
        ds.AccessReviewerCampaignSummary.identitiesReviewedCount,
        ds.AccessReviewerCampaignSummary.identitiesWithAccessFlaggedForReviewCount,
    )
def list_trivial_user_fields_AccessReviewerCampaignSummary(ds: DSLSchema):
    """ List trivial fields of the AccessReviewerCampaignSummary type accessible to USER role """
    return (
        ds.AccessReviewerCampaignSummary.identitiesReviewedCount,
        ds.AccessReviewerCampaignSummary.identitiesWithAccessFlaggedForReviewCount,
    )
def list_trivial_fields_CampaignReviewersGroupedByStatus(ds: DSLSchema):
    """ List all trivial fields of the CampaignReviewersGroupedByStatus type """
    return (
        ds.CampaignReviewersGroupedByStatus.status,
        ds.CampaignReviewersGroupedByStatus.count,
    )
def list_trivial_user_fields_CampaignReviewersGroupedByStatus(ds: DSLSchema):
    """ List trivial fields of the CampaignReviewersGroupedByStatus type accessible to USER role """
    return (
        ds.CampaignReviewersGroupedByStatus.status,
        ds.CampaignReviewersGroupedByStatus.count,
    )
def list_trivial_fields_CampaignReviewersGroupedByIdentityState(ds: DSLSchema):
    """ List all trivial fields of the CampaignReviewersGroupedByIdentityState type """
    return (
        ds.CampaignReviewersGroupedByIdentityState.state,
        ds.CampaignReviewersGroupedByIdentityState.count,
    )
def list_trivial_user_fields_CampaignReviewersGroupedByIdentityState(ds: DSLSchema):
    """ List trivial fields of the CampaignReviewersGroupedByIdentityState type accessible to USER role """
    return (
        ds.CampaignReviewersGroupedByIdentityState.state,
        ds.CampaignReviewersGroupedByIdentityState.count,
    )
def list_trivial_fields_AccessReviewerCampaignData(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewerCampaignData type """
    return (
        ds.AccessReviewerCampaignData.id,
        ds.AccessReviewerCampaignData.isReviewerReassigned,
        ds.AccessReviewerCampaignData.originalReviewerAssignmentReason,
    )
def list_trivial_user_fields_AccessReviewerCampaignData(ds: DSLSchema):
    """ List trivial fields of the AccessReviewerCampaignData type accessible to USER role """
    return (
        ds.AccessReviewerCampaignData.id,
        ds.AccessReviewerCampaignData.isReviewerReassigned,
        ds.AccessReviewerCampaignData.originalReviewerAssignmentReason,
    )
def list_trivial_fields_AccessReviewerCampaignDataV2(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewerCampaignDataV2 type """
    return (
        ds.AccessReviewerCampaignDataV2.assignmentType,
        ds.AccessReviewerCampaignDataV2.originalReviewerAssignmentReason,
    )
def list_trivial_user_fields_AccessReviewerCampaignDataV2(ds: DSLSchema):
    """ List trivial fields of the AccessReviewerCampaignDataV2 type accessible to USER role """
    return (
        ds.AccessReviewerCampaignDataV2.assignmentType,
        ds.AccessReviewerCampaignDataV2.originalReviewerAssignmentReason,
    )
def list_trivial_fields_AccessReviewsGroupedConnection(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewsGroupedConnection type """
    return (
    )
def list_trivial_fields_AccessReviewsGroupedEdge(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewsGroupedEdge type """
    return (
    )
def list_trivial_fields_AccessReviewsGroupedNode(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewsGroupedNode type """
    return (
        ds.AccessReviewsGroupedNode.reviewerDetailsId,
        ds.AccessReviewsGroupedNode.providerId,
    )
def list_trivial_user_fields_AccessReviewsGroupedNode(ds: DSLSchema):
    """ List trivial fields of the AccessReviewsGroupedNode type accessible to USER role """
    return (
        ds.AccessReviewsGroupedNode.reviewerDetailsId,
    )
def list_trivial_fields_AccessReviewsReviewerGroupedConnection(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewsReviewerGroupedConnection type """
    return (
    )
def list_trivial_fields_AccessReviewsReviewerGroupedEdge(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewsReviewerGroupedEdge type """
    return (
    )
def list_trivial_fields_AccessReviewsReviewerGroupedNode(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewsReviewerGroupedNode type """
    return (
        ds.AccessReviewsReviewerGroupedNode.reviewerIdentityId,
        ds.AccessReviewsReviewerGroupedNode.reviewerName,
        ds.AccessReviewsReviewerGroupedNode.reviewerEmail,
    )
def list_trivial_user_fields_AccessReviewsReviewerGroupedNode(ds: DSLSchema):
    """ List trivial fields of the AccessReviewsReviewerGroupedNode type accessible to USER role """
    return (
        ds.AccessReviewsReviewerGroupedNode.reviewerIdentityId,
        ds.AccessReviewsReviewerGroupedNode.reviewerName,
        ds.AccessReviewsReviewerGroupedNode.reviewerEmail,
    )
def list_trivial_fields_AccessReviewsDepartmentGroupedConnection(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewsDepartmentGroupedConnection type """
    return (
    )
def list_trivial_fields_AccessReviewsDepartmentGroupedEdge(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewsDepartmentGroupedEdge type """
    return (
    )
def list_trivial_fields_AccessReviewsDepartmentGroupedNode(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewsDepartmentGroupedNode type """
    return (
        ds.AccessReviewsDepartmentGroupedNode.department,
    )
def list_trivial_user_fields_AccessReviewsDepartmentGroupedNode(ds: DSLSchema):
    """ List trivial fields of the AccessReviewsDepartmentGroupedNode type accessible to USER role """
    return (
        ds.AccessReviewsDepartmentGroupedNode.department,
    )
def list_trivial_fields_CampaignCustodiansConnection(ds: DSLSchema):
    """ List all trivial fields of the CampaignCustodiansConnection type """
    return (
    )
def list_trivial_fields_CampaignCustodianEdge(ds: DSLSchema):
    """ List all trivial fields of the CampaignCustodianEdge type """
    return (
    )
def list_trivial_fields_CampaignCustodianNode(ds: DSLSchema):
    """ List all trivial fields of the CampaignCustodianNode type """
    return (
        ds.CampaignCustodianNode.custodianIdentityId,
        ds.CampaignCustodianNode.custodianName,
        ds.CampaignCustodianNode.custodianEmail,
        ds.CampaignCustodianNode.custodianDepartment,
        ds.CampaignCustodianNode.accessesCount,
        ds.CampaignCustodianNode.reviewedCount,
    )
def list_trivial_user_fields_CampaignCustodianNode(ds: DSLSchema):
    """ List trivial fields of the CampaignCustodianNode type accessible to USER role """
    return (
        ds.CampaignCustodianNode.custodianIdentityId,
        ds.CampaignCustodianNode.custodianName,
        ds.CampaignCustodianNode.custodianEmail,
        ds.CampaignCustodianNode.custodianDepartment,
        ds.CampaignCustodianNode.accessesCount,
        ds.CampaignCustodianNode.reviewedCount,
    )
def list_trivial_fields_CampaignCustodianSummary(ds: DSLSchema):
    """ List all trivial fields of the CampaignCustodianSummary type """
    return (
        ds.CampaignCustodianSummary.reviewerCount,
        ds.CampaignCustodianSummary.reviewsCount,
    )
def list_trivial_user_fields_CampaignCustodianSummary(ds: DSLSchema):
    """ List trivial fields of the CampaignCustodianSummary type accessible to USER role """
    return (
        ds.CampaignCustodianSummary.reviewerCount,
        ds.CampaignCustodianSummary.reviewsCount,
    )
def list_trivial_fields_CampaignCustodianDepartmentReviewSummary(ds: DSLSchema):
    """ List all trivial fields of the CampaignCustodianDepartmentReviewSummary type """
    return (
        ds.CampaignCustodianDepartmentReviewSummary.department,
        ds.CampaignCustodianDepartmentReviewSummary.reviewsCount,
    )
def list_trivial_user_fields_CampaignCustodianDepartmentReviewSummary(ds: DSLSchema):
    """ List trivial fields of the CampaignCustodianDepartmentReviewSummary type accessible to USER role """
    return (
        ds.CampaignCustodianDepartmentReviewSummary.department,
        ds.CampaignCustodianDepartmentReviewSummary.reviewsCount,
    )
def list_trivial_fields_AccessReviewsIdentityGroupedConnection(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewsIdentityGroupedConnection type """
    return (
    )
def list_trivial_fields_AccessReviewsIdentityGroupedEdge(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewsIdentityGroupedEdge type """
    return (
    )
def list_trivial_fields_AccessReviewsIdentityGroupedNode(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewsIdentityGroupedNode type """
    return (
        ds.AccessReviewsIdentityGroupedNode.reviewerDetailsId,
        ds.AccessReviewsIdentityGroupedNode.identityId,
        ds.AccessReviewsIdentityGroupedNode.identityName,
    )
def list_trivial_user_fields_AccessReviewsIdentityGroupedNode(ds: DSLSchema):
    """ List trivial fields of the AccessReviewsIdentityGroupedNode type accessible to USER role """
    return (
        ds.AccessReviewsIdentityGroupedNode.reviewerDetailsId,
        ds.AccessReviewsIdentityGroupedNode.identityId,
        ds.AccessReviewsIdentityGroupedNode.identityName,
    )
def list_trivial_fields_AccessReviewsOriginalReviewerGroupedConnection(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewsOriginalReviewerGroupedConnection type """
    return (
    )
def list_trivial_fields_AccessReviewsOriginalReviewerGroupedEdge(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewsOriginalReviewerGroupedEdge type """
    return (
    )
def list_trivial_fields_AccessReviewsOriginalReviewerGroupedNode(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewsOriginalReviewerGroupedNode type """
    return (
        ds.AccessReviewsOriginalReviewerGroupedNode.reviewerDetailsId,
        ds.AccessReviewsOriginalReviewerGroupedNode.originalReviewerId,
        ds.AccessReviewsOriginalReviewerGroupedNode.originalReviewerName,
    )
def list_trivial_user_fields_AccessReviewsOriginalReviewerGroupedNode(ds: DSLSchema):
    """ List trivial fields of the AccessReviewsOriginalReviewerGroupedNode type accessible to USER role """
    return (
        ds.AccessReviewsOriginalReviewerGroupedNode.reviewerDetailsId,
        ds.AccessReviewsOriginalReviewerGroupedNode.originalReviewerId,
        ds.AccessReviewsOriginalReviewerGroupedNode.originalReviewerName,
    )
def list_trivial_fields_AccessReviewsConnection(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewsConnection type """
    return (
    )
def list_trivial_fields_AccessReviewEdge(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewEdge type """
    return (
    )
def list_trivial_fields_AccessReviewPolicySnapshot(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewPolicySnapshot type """
    return (
        ds.AccessReviewPolicySnapshot.id,
        ds.AccessReviewPolicySnapshot.name,
        ds.AccessReviewPolicySnapshot.riskLevel,
        ds.AccessReviewPolicySnapshot.blastRisk,
        ds.AccessReviewPolicySnapshot.blastRiskLevel,
        ds.AccessReviewPolicySnapshot.isBlastRiskComputed,
        ds.AccessReviewPolicySnapshot.type,
        ds.AccessReviewPolicySnapshot.effectivePermissionLabel,
        ds.AccessReviewPolicySnapshot.externalId,
    )
def list_trivial_user_fields_AccessReviewPolicySnapshot(ds: DSLSchema):
    """ List trivial fields of the AccessReviewPolicySnapshot type accessible to USER role """
    return (
        ds.AccessReviewPolicySnapshot.id,
        ds.AccessReviewPolicySnapshot.name,
        ds.AccessReviewPolicySnapshot.blastRisk,
        ds.AccessReviewPolicySnapshot.type,
        ds.AccessReviewPolicySnapshot.effectivePermissionLabel,
        ds.AccessReviewPolicySnapshot.externalId,
    )
def list_trivial_fields_AssignmentConfigurationSnapshotData(ds: DSLSchema):
    """ List all trivial fields of the AssignmentConfigurationSnapshotData type """
    return (
        ds.AssignmentConfigurationSnapshotData.assignmentType,
        ds.AssignmentConfigurationSnapshotData.isDirectBinding,
    )
def list_trivial_user_fields_AssignmentConfigurationSnapshotData(ds: DSLSchema):
    """ List trivial fields of the AssignmentConfigurationSnapshotData type accessible to USER role """
    return (
        ds.AssignmentConfigurationSnapshotData.assignmentType,
    )
def list_trivial_fields_SnapshotProviderData(ds: DSLSchema):
    """ List all trivial fields of the SnapshotProviderData type """
    return (
        ds.SnapshotProviderData.id,
        ds.SnapshotProviderData.name,
        ds.SnapshotProviderData.type,
        ds.SnapshotProviderData.category,
        ds.SnapshotProviderData.isPrimaryIdentityProvider,
    )
def list_trivial_user_fields_SnapshotProviderData(ds: DSLSchema):
    """ List trivial fields of the SnapshotProviderData type accessible to USER role """
    return (
        ds.SnapshotProviderData.id,
        ds.SnapshotProviderData.name,
        ds.SnapshotProviderData.type,
        ds.SnapshotProviderData.category,
        ds.SnapshotProviderData.isPrimaryIdentityProvider,
    )
def list_trivial_fields_SnapshotAccountData(ds: DSLSchema):
    """ List all trivial fields of the SnapshotAccountData type """
    return (
        ds.SnapshotAccountData.id,
        ds.SnapshotAccountData.name,
        ds.SnapshotAccountData.mode,
        ds.SnapshotAccountData.accountType,
        ds.SnapshotAccountData.accountCategory,
        ds.SnapshotAccountData.environment,
        ds.SnapshotAccountData.sensitive,
    )
def list_trivial_user_fields_SnapshotAccountData(ds: DSLSchema):
    """ List trivial fields of the SnapshotAccountData type accessible to USER role """
    return (
        ds.SnapshotAccountData.id,
        ds.SnapshotAccountData.name,
        ds.SnapshotAccountData.mode,
        ds.SnapshotAccountData.accountType,
        ds.SnapshotAccountData.accountCategory,
        ds.SnapshotAccountData.environment,
        ds.SnapshotAccountData.sensitive,
    )
def list_trivial_fields_SnapshotIdentityData(ds: DSLSchema):
    """ List all trivial fields of the SnapshotIdentityData type """
    return (
        ds.SnapshotIdentityData.id,
        ds.SnapshotIdentityData.name,
        ds.SnapshotIdentityData.username,
        ds.SnapshotIdentityData.email,
        ds.SnapshotIdentityData.state,
        ds.SnapshotIdentityData.type,
    )
def list_trivial_user_fields_SnapshotIdentityData(ds: DSLSchema):
    """ List trivial fields of the SnapshotIdentityData type accessible to USER role """
    return (
        ds.SnapshotIdentityData.id,
        ds.SnapshotIdentityData.name,
        ds.SnapshotIdentityData.username,
        ds.SnapshotIdentityData.email,
        ds.SnapshotIdentityData.state,
        ds.SnapshotIdentityData.type,
    )
def list_trivial_fields_SnapshotPrincipalUserData(ds: DSLSchema):
    """ List all trivial fields of the SnapshotPrincipalUserData type """
    return (
        ds.SnapshotPrincipalUserData.identityOriginType,
        ds.SnapshotPrincipalUserData.originId,
        ds.SnapshotPrincipalUserData.originName,
        ds.SnapshotPrincipalUserData.originUserId,
        ds.SnapshotPrincipalUserData.originUserName,
        ds.SnapshotPrincipalUserData.originUserUsername,
        ds.SnapshotPrincipalUserData.originUserEmail,
        ds.SnapshotPrincipalUserData.originUserExternalId,
        ds.SnapshotPrincipalUserData.state,
        ds.SnapshotPrincipalUserData.blastRisk,
        ds.SnapshotPrincipalUserData.blastRiskLevel,
    )
def list_trivial_user_fields_SnapshotPrincipalUserData(ds: DSLSchema):
    """ List trivial fields of the SnapshotPrincipalUserData type accessible to USER role """
    return (
        ds.SnapshotPrincipalUserData.identityOriginType,
        ds.SnapshotPrincipalUserData.originId,
        ds.SnapshotPrincipalUserData.originName,
        ds.SnapshotPrincipalUserData.originUserId,
        ds.SnapshotPrincipalUserData.originUserName,
        ds.SnapshotPrincipalUserData.originUserUsername,
        ds.SnapshotPrincipalUserData.originUserEmail,
        ds.SnapshotPrincipalUserData.originUserExternalId,
        ds.SnapshotPrincipalUserData.state,
        ds.SnapshotPrincipalUserData.blastRisk,
        ds.SnapshotPrincipalUserData.blastRiskLevel,
    )
def list_trivial_fields_SnapshotScopeData(ds: DSLSchema):
    """ List all trivial fields of the SnapshotScopeData type """
    return (
        ds.SnapshotScopeData.id,
        ds.SnapshotScopeData.name,
        ds.SnapshotScopeData.scopeType,
        ds.SnapshotScopeData.externalId,
        ds.SnapshotScopeData.isInherited,
        ds.SnapshotScopeData.providerId,
        ds.SnapshotScopeData.description,
    )
def list_trivial_user_fields_SnapshotScopeData(ds: DSLSchema):
    """ List trivial fields of the SnapshotScopeData type accessible to USER role """
    return (
        ds.SnapshotScopeData.id,
        ds.SnapshotScopeData.name,
        ds.SnapshotScopeData.scopeType,
        ds.SnapshotScopeData.externalId,
        ds.SnapshotScopeData.isInherited,
        ds.SnapshotScopeData.providerId,
        ds.SnapshotScopeData.description,
    )
def list_trivial_fields_SnapshotAgentInstanceData(ds: DSLSchema):
    """ List all trivial fields of the SnapshotAgentInstanceData type """
    return (
        ds.SnapshotAgentInstanceData.id,
        ds.SnapshotAgentInstanceData.name,
        ds.SnapshotAgentInstanceData.externalId,
        ds.SnapshotAgentInstanceData.externalResourceType,
        ds.SnapshotAgentInstanceData.blastRisk,
        ds.SnapshotAgentInstanceData.blastRiskLevel,
        ds.SnapshotAgentInstanceData.providerId,
        ds.SnapshotAgentInstanceData.accountId,
        ds.SnapshotAgentInstanceData.agentId,
    )
def list_trivial_user_fields_SnapshotAgentInstanceData(ds: DSLSchema):
    """ List trivial fields of the SnapshotAgentInstanceData type accessible to USER role """
    return (
        ds.SnapshotAgentInstanceData.id,
        ds.SnapshotAgentInstanceData.name,
        ds.SnapshotAgentInstanceData.externalId,
        ds.SnapshotAgentInstanceData.externalResourceType,
        ds.SnapshotAgentInstanceData.blastRisk,
        ds.SnapshotAgentInstanceData.blastRiskLevel,
        ds.SnapshotAgentInstanceData.providerId,
        ds.SnapshotAgentInstanceData.accountId,
        ds.SnapshotAgentInstanceData.agentId,
    )
def list_trivial_fields_SnapshotGroupData(ds: DSLSchema):
    """ List all trivial fields of the SnapshotGroupData type """
    return (
        ds.SnapshotGroupData.id,
        ds.SnapshotGroupData.name,
        ds.SnapshotGroupData.externalId,
        ds.SnapshotGroupData.type,
        ds.SnapshotGroupData.providerId,
    )
def list_trivial_user_fields_SnapshotGroupData(ds: DSLSchema):
    """ List trivial fields of the SnapshotGroupData type accessible to USER role """
    return (
        ds.SnapshotGroupData.id,
        ds.SnapshotGroupData.name,
        ds.SnapshotGroupData.externalId,
        ds.SnapshotGroupData.type,
        ds.SnapshotGroupData.providerId,
    )
def list_trivial_fields_SnapshotRoleData(ds: DSLSchema):
    """ List all trivial fields of the SnapshotRoleData type """
    return (
        ds.SnapshotRoleData.id,
        ds.SnapshotRoleData.name,
        ds.SnapshotRoleData.blastRiskLevel,
        ds.SnapshotRoleData.providerId,
    )
def list_trivial_user_fields_SnapshotRoleData(ds: DSLSchema):
    """ List trivial fields of the SnapshotRoleData type accessible to USER role """
    return (
        ds.SnapshotRoleData.id,
        ds.SnapshotRoleData.name,
        ds.SnapshotRoleData.blastRiskLevel,
        ds.SnapshotRoleData.providerId,
    )
def list_trivial_fields_AccessAssignmentData(ds: DSLSchema):
    """ List all trivial fields of the AccessAssignmentData type """
    return (
        ds.AccessAssignmentData.principalId,
        ds.AccessAssignmentData.principalUsername,
        ds.AccessAssignmentData.identityId,
        ds.AccessAssignmentData.policyId,
        ds.AccessAssignmentData.roleName,
        ds.AccessAssignmentData.identityStatus,
        ds.AccessAssignmentData.principalType,
    )
def list_trivial_user_fields_AccessAssignmentData(ds: DSLSchema):
    """ List trivial fields of the AccessAssignmentData type accessible to USER role """
    return (
        ds.AccessAssignmentData.principalId,
        ds.AccessAssignmentData.principalUsername,
        ds.AccessAssignmentData.identityId,
        ds.AccessAssignmentData.policyId,
        ds.AccessAssignmentData.roleName,
        ds.AccessAssignmentData.identityStatus,
        ds.AccessAssignmentData.principalType,
    )
def list_trivial_fields_UarEligibilityInformation(ds: DSLSchema):
    """ List all trivial fields of the UarEligibilityInformation type """
    return (
        ds.UarEligibilityInformation.eligibilityAccessType,
        ds.UarEligibilityInformation.eligibilityIds,
        ds.UarEligibilityInformation.overallEligibilityStatus,
        ds.UarEligibilityInformation.snapshotEligibilityData,
    )
def list_trivial_user_fields_UarEligibilityInformation(ds: DSLSchema):
    """ List trivial fields of the UarEligibilityInformation type accessible to USER role """
    return (
        ds.UarEligibilityInformation.eligibilityAccessType,
        ds.UarEligibilityInformation.eligibilityIds,
        ds.UarEligibilityInformation.snapshotEligibilityData,
    )
def list_trivial_fields_ActivitySnapshot(ds: DSLSchema):
    """ List all trivial fields of the ActivitySnapshot type """
    return (
        ds.ActivitySnapshot.providerId,
        ds.ActivitySnapshot.accountId,
        ds.ActivitySnapshot.timestamp,
        ds.ActivitySnapshot.action,
        ds.ActivitySnapshot.identityIncarnationId,
        ds.ActivitySnapshot.policyId,
        ds.ActivitySnapshot.policyName,
        ds.ActivitySnapshot.accessType,
    )
def list_trivial_user_fields_ActivitySnapshot(ds: DSLSchema):
    """ List trivial fields of the ActivitySnapshot type accessible to USER role """
    return (
        ds.ActivitySnapshot.timestamp,
    )
def list_trivial_fields_AssignmentConfigurationSnapshotConnection(ds: DSLSchema):
    """ List all trivial fields of the AssignmentConfigurationSnapshotConnection type """
    return (
    )
def list_trivial_fields_AssignmentConfigurationSnapshotEdge(ds: DSLSchema):
    """ List all trivial fields of the AssignmentConfigurationSnapshotEdge type """
    return (
    )
def list_trivial_fields_AccessReview(ds: DSLSchema):
    """ List all trivial fields of the AccessReview type """
    return (
        ds.AccessReview.id,
        ds.AccessReview.campaignId,
        ds.AccessReview.campaignName,
        ds.AccessReview.entitlementType,
        ds.AccessReview.assignedReviewerId,
        ds.AccessReview.assignedReviewerName,
        ds.AccessReview.assignedReviewerIds,
        ds.AccessReview.originalReviewerId,
        ds.AccessReview.originalReviewerName,
        ds.AccessReview.originalReviewerIds,
        ds.AccessReview.accessReviewerCampaignDataId,
        ds.AccessReview.originalReviewerAssignmentReason,
        ds.AccessReview.hrType,
        ds.AccessReview.department,
        ds.AccessReview.businessTitle,
    )
def list_trivial_user_fields_AccessReview(ds: DSLSchema):
    """ List trivial fields of the AccessReview type accessible to USER role """
    return (
        ds.AccessReview.id,
        ds.AccessReview.campaignId,
        ds.AccessReview.campaignName,
        ds.AccessReview.entitlementType,
        ds.AccessReview.assignedReviewerId,
        ds.AccessReview.assignedReviewerName,
        ds.AccessReview.assignedReviewerIds,
        ds.AccessReview.originalReviewerId,
        ds.AccessReview.originalReviewerName,
        ds.AccessReview.originalReviewerIds,
        ds.AccessReview.accessReviewerCampaignDataId,
        ds.AccessReview.originalReviewerAssignmentReason,
        ds.AccessReview.hrType,
        ds.AccessReview.department,
        ds.AccessReview.businessTitle,
    )
def list_trivial_fields_ChangeAssetOwnerActionDisplayData(ds: DSLSchema):
    """ List all trivial fields of the ChangeAssetOwnerActionDisplayData type """
    return (
        ds.ChangeAssetOwnerActionDisplayData.newOwnerIdentityId,
        ds.ChangeAssetOwnerActionDisplayData.reason,
    )
def list_trivial_user_fields_ChangeAssetOwnerActionDisplayData(ds: DSLSchema):
    """ List trivial fields of the ChangeAssetOwnerActionDisplayData type accessible to USER role """
    return (
        ds.ChangeAssetOwnerActionDisplayData.newOwnerIdentityId,
        ds.ChangeAssetOwnerActionDisplayData.reason,
    )
def list_trivial_fields_AccessReviewLevelledReviewerDetails(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewLevelledReviewerDetails type """
    return (
        ds.AccessReviewLevelledReviewerDetails.currentLevel,
        ds.AccessReviewLevelledReviewerDetails.totalLevels,
    )
def list_trivial_user_fields_AccessReviewLevelledReviewerDetails(ds: DSLSchema):
    """ List trivial fields of the AccessReviewLevelledReviewerDetails type accessible to USER role """
    return (
        ds.AccessReviewLevelledReviewerDetails.currentLevel,
        ds.AccessReviewLevelledReviewerDetails.totalLevels,
    )
def list_trivial_fields_AccessReviewLevelledReviewerDetail(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewLevelledReviewerDetail type """
    return (
        ds.AccessReviewLevelledReviewerDetail.assignedReviewerId,
        ds.AccessReviewLevelledReviewerDetail.assignedReviewerName,
        ds.AccessReviewLevelledReviewerDetail.assignedReviewerEmail,
        ds.AccessReviewLevelledReviewerDetail.originalReviewerId,
        ds.AccessReviewLevelledReviewerDetail.originalReviewerName,
        ds.AccessReviewLevelledReviewerDetail.originalReviewerAssignmentReason,
    )
def list_trivial_user_fields_AccessReviewLevelledReviewerDetail(ds: DSLSchema):
    """ List trivial fields of the AccessReviewLevelledReviewerDetail type accessible to USER role """
    return (
        ds.AccessReviewLevelledReviewerDetail.originalReviewerAssignmentReason,
    )
def list_trivial_fields_AccessReviewReviewStatus(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewReviewStatus type """
    return (
        ds.AccessReviewReviewStatus.status,
        ds.AccessReviewReviewStatus.reason,
        ds.AccessReviewReviewStatus.updatedAt,
        ds.AccessReviewReviewStatus.updatedById,
        ds.AccessReviewReviewStatus.updatedByIdentityName,
        ds.AccessReviewReviewStatus.updatedByIdentityState,
        ds.AccessReviewReviewStatus.updatedByIdentityEmail,
        ds.AccessReviewReviewStatus.locked,
    )
def list_trivial_user_fields_AccessReviewReviewStatus(ds: DSLSchema):
    """ List trivial fields of the AccessReviewReviewStatus type accessible to USER role """
    return (
        ds.AccessReviewReviewStatus.status,
        ds.AccessReviewReviewStatus.reason,
        ds.AccessReviewReviewStatus.updatedAt,
        ds.AccessReviewReviewStatus.updatedById,
        ds.AccessReviewReviewStatus.updatedByIdentityName,
        ds.AccessReviewReviewStatus.updatedByIdentityState,
        ds.AccessReviewReviewStatus.updatedByIdentityEmail,
        ds.AccessReviewReviewStatus.locked,
    )
def list_trivial_fields_CampaignTemplatesConnection(ds: DSLSchema):
    """ List all trivial fields of the CampaignTemplatesConnection type """
    return (
    )
def list_trivial_fields_CampaignTemplateEdge(ds: DSLSchema):
    """ List all trivial fields of the CampaignTemplateEdge type """
    return (
    )
def list_trivial_fields_CampaignTemplate(ds: DSLSchema):
    """ List all trivial fields of the CampaignTemplate type """
    return (
        ds.CampaignTemplate.id,
        ds.CampaignTemplate.name,
        ds.CampaignTemplate.createdAt,
        ds.CampaignTemplate.entitlementType,
        ds.CampaignTemplate.campaignType,
        ds.CampaignTemplate.nhiKeyRotationMode,
        ds.CampaignTemplate.description,
        ds.CampaignTemplate.scheduled,
        ds.CampaignTemplate.fallbackReviewerId,
        ds.CampaignTemplate.disableSelfReview,
        ds.CampaignTemplate.restrictReassignmentToOwners,
        ds.CampaignTemplate.smtpIntegrationId,
        ds.CampaignTemplate.createdByIdentityId,
        ds.CampaignTemplate.templateRelationships,
    )
def list_trivial_user_fields_CampaignTemplate(ds: DSLSchema):
    """ List trivial fields of the CampaignTemplate type accessible to USER role """
    return (
        ds.CampaignTemplate.id,
        ds.CampaignTemplate.name,
        ds.CampaignTemplate.createdAt,
        ds.CampaignTemplate.entitlementType,
        ds.CampaignTemplate.campaignType,
        ds.CampaignTemplate.nhiKeyRotationMode,
        ds.CampaignTemplate.description,
        ds.CampaignTemplate.scheduled,
        ds.CampaignTemplate.restrictReassignmentToOwners,
        ds.CampaignTemplate.smtpIntegrationId,
        ds.CampaignTemplate.createdByIdentityId,
        ds.CampaignTemplate.templateRelationships,
    )
def list_trivial_fields_IdentityOpsInsightDataList(ds: DSLSchema):
    """ List all trivial fields of the IdentityOpsInsightDataList type """
    return (
    )
def list_trivial_fields_RiskFactorDataList(ds: DSLSchema):
    """ List all trivial fields of the RiskFactorDataList type """
    return (
    )
def list_trivial_fields_PolicyOpsInsightDataList(ds: DSLSchema):
    """ List all trivial fields of the PolicyOpsInsightDataList type """
    return (
    )
def list_trivial_fields_CampaignUserDataConnection(ds: DSLSchema):
    """ List all trivial fields of the CampaignUserDataConnection type """
    return (
    )
def list_trivial_fields_CampaignUserDataEdge(ds: DSLSchema):
    """ List all trivial fields of the CampaignUserDataEdge type """
    return (
    )
def list_trivial_fields_NhiKeyRotationsConnection(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationsConnection type """
    return (
    )
def list_trivial_fields_NhiKeyRotationEdge(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationEdge type """
    return (
    )
def list_trivial_fields_NhiKeyRotationData(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationData type """
    return (
        ds.NhiKeyRotationData.reviewerSource,
        ds.NhiKeyRotationData.workflowStatus,
        ds.NhiKeyRotationData.accessReviewId,
    )
def list_trivial_user_fields_NhiKeyRotationData(ds: DSLSchema):
    """ List trivial fields of the NhiKeyRotationData type accessible to USER role """
    return (
        ds.NhiKeyRotationData.reviewerSource,
        ds.NhiKeyRotationData.workflowStatus,
        ds.NhiKeyRotationData.accessReviewId,
    )
def list_trivial_fields_NhiKeyRotationTrailEvent(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationTrailEvent type """
    return (
        ds.NhiKeyRotationTrailEvent.occurredAt,
    )
def list_trivial_user_fields_NhiKeyRotationTrailEvent(ds: DSLSchema):
    """ List trivial fields of the NhiKeyRotationTrailEvent type accessible to USER role """
    return (
        ds.NhiKeyRotationTrailEvent.occurredAt,
    )
def list_trivial_fields_NhiKeyRotationReplacementKeyCreatedEvent(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationReplacementKeyCreatedEvent type """
    return (
        ds.NhiKeyRotationReplacementKeyCreatedEvent.successorAccessKeyId,
        ds.NhiKeyRotationReplacementKeyCreatedEvent.successorAccessKeyExternalId,
    )
def list_trivial_user_fields_NhiKeyRotationReplacementKeyCreatedEvent(ds: DSLSchema):
    """ List trivial fields of the NhiKeyRotationReplacementKeyCreatedEvent type accessible to USER role """
    return (
        ds.NhiKeyRotationReplacementKeyCreatedEvent.successorAccessKeyId,
        ds.NhiKeyRotationReplacementKeyCreatedEvent.successorAccessKeyExternalId,
    )
def list_trivial_fields_NhiKeyRotationReplacementKeyCreationFailedEvent(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationReplacementKeyCreationFailedEvent type """
    return (
        ds.NhiKeyRotationReplacementKeyCreationFailedEvent.errorMessage,
        ds.NhiKeyRotationReplacementKeyCreationFailedEvent.attempts,
    )
def list_trivial_user_fields_NhiKeyRotationReplacementKeyCreationFailedEvent(ds: DSLSchema):
    """ List trivial fields of the NhiKeyRotationReplacementKeyCreationFailedEvent type accessible to USER role """
    return (
        ds.NhiKeyRotationReplacementKeyCreationFailedEvent.errorMessage,
        ds.NhiKeyRotationReplacementKeyCreationFailedEvent.attempts,
    )
def list_trivial_fields_NhiKeyRotationMarkedForDecommissioningEvent(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationMarkedForDecommissioningEvent type """
    return (
        ds.NhiKeyRotationMarkedForDecommissioningEvent.successorAccessKeyId,
    )
def list_trivial_user_fields_NhiKeyRotationMarkedForDecommissioningEvent(ds: DSLSchema):
    """ List trivial fields of the NhiKeyRotationMarkedForDecommissioningEvent type accessible to USER role """
    return (
        ds.NhiKeyRotationMarkedForDecommissioningEvent.successorAccessKeyId,
    )
def list_trivial_fields_NhiKeyRotationCoolOffStartedEvent(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationCoolOffStartedEvent type """
    return (
        ds.NhiKeyRotationCoolOffStartedEvent.coolOffEndsAt,
        ds.NhiKeyRotationCoolOffStartedEvent.coolOffDays,
    )
def list_trivial_user_fields_NhiKeyRotationCoolOffStartedEvent(ds: DSLSchema):
    """ List trivial fields of the NhiKeyRotationCoolOffStartedEvent type accessible to USER role """
    return (
        ds.NhiKeyRotationCoolOffStartedEvent.coolOffEndsAt,
        ds.NhiKeyRotationCoolOffStartedEvent.coolOffDays,
    )
def list_trivial_fields_NhiKeyRotationOldKeyStillInUseEvent(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationOldKeyStillInUseEvent type """
    return (
        ds.NhiKeyRotationOldKeyStillInUseEvent.lastUsedAt,
    )
def list_trivial_user_fields_NhiKeyRotationOldKeyStillInUseEvent(ds: DSLSchema):
    """ List trivial fields of the NhiKeyRotationOldKeyStillInUseEvent type accessible to USER role """
    return (
        ds.NhiKeyRotationOldKeyStillInUseEvent.lastUsedAt,
    )
def list_trivial_fields_NhiKeyRotationAwaitingDecommissionApprovalEvent(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationAwaitingDecommissionApprovalEvent type """
    return (
        ds.NhiKeyRotationAwaitingDecommissionApprovalEvent.previousRevocationStatus,
    )
def list_trivial_user_fields_NhiKeyRotationAwaitingDecommissionApprovalEvent(ds: DSLSchema):
    """ List trivial fields of the NhiKeyRotationAwaitingDecommissionApprovalEvent type accessible to USER role """
    return (
        ds.NhiKeyRotationAwaitingDecommissionApprovalEvent.previousRevocationStatus,
    )
def list_trivial_fields_NhiKeyRotationNewKeyOwnerNotifiedEvent(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationNewKeyOwnerNotifiedEvent type """
    return (
        ds.NhiKeyRotationNewKeyOwnerNotifiedEvent.recipientId,
        ds.NhiKeyRotationNewKeyOwnerNotifiedEvent.recipientName,
        ds.NhiKeyRotationNewKeyOwnerNotifiedEvent.recipientEmail,
        ds.NhiKeyRotationNewKeyOwnerNotifiedEvent.recipientSource,
        ds.NhiKeyRotationNewKeyOwnerNotifiedEvent.successorAccessKeyExternalId,
    )
def list_trivial_user_fields_NhiKeyRotationNewKeyOwnerNotifiedEvent(ds: DSLSchema):
    """ List trivial fields of the NhiKeyRotationNewKeyOwnerNotifiedEvent type accessible to USER role """
    return (
        ds.NhiKeyRotationNewKeyOwnerNotifiedEvent.recipientId,
        ds.NhiKeyRotationNewKeyOwnerNotifiedEvent.recipientName,
        ds.NhiKeyRotationNewKeyOwnerNotifiedEvent.recipientEmail,
        ds.NhiKeyRotationNewKeyOwnerNotifiedEvent.recipientSource,
        ds.NhiKeyRotationNewKeyOwnerNotifiedEvent.successorAccessKeyExternalId,
    )
def list_trivial_fields_NhiKeyRotationDecommissionApprovalRequestedEvent(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationDecommissionApprovalRequestedEvent type """
    return (
        ds.NhiKeyRotationDecommissionApprovalRequestedEvent.recipientId,
        ds.NhiKeyRotationDecommissionApprovalRequestedEvent.recipientName,
        ds.NhiKeyRotationDecommissionApprovalRequestedEvent.recipientEmail,
        ds.NhiKeyRotationDecommissionApprovalRequestedEvent.recipientSource,
    )
def list_trivial_user_fields_NhiKeyRotationDecommissionApprovalRequestedEvent(ds: DSLSchema):
    """ List trivial fields of the NhiKeyRotationDecommissionApprovalRequestedEvent type accessible to USER role """
    return (
        ds.NhiKeyRotationDecommissionApprovalRequestedEvent.recipientId,
        ds.NhiKeyRotationDecommissionApprovalRequestedEvent.recipientName,
        ds.NhiKeyRotationDecommissionApprovalRequestedEvent.recipientEmail,
        ds.NhiKeyRotationDecommissionApprovalRequestedEvent.recipientSource,
    )
def list_trivial_fields_NhiKeyRotationRotationReminderSentEvent(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationRotationReminderSentEvent type """
    return (
        ds.NhiKeyRotationRotationReminderSentEvent.recipientId,
        ds.NhiKeyRotationRotationReminderSentEvent.recipientName,
        ds.NhiKeyRotationRotationReminderSentEvent.recipientEmail,
        ds.NhiKeyRotationRotationReminderSentEvent.recipientSource,
    )
def list_trivial_user_fields_NhiKeyRotationRotationReminderSentEvent(ds: DSLSchema):
    """ List trivial fields of the NhiKeyRotationRotationReminderSentEvent type accessible to USER role """
    return (
        ds.NhiKeyRotationRotationReminderSentEvent.recipientId,
        ds.NhiKeyRotationRotationReminderSentEvent.recipientName,
        ds.NhiKeyRotationRotationReminderSentEvent.recipientEmail,
        ds.NhiKeyRotationRotationReminderSentEvent.recipientSource,
    )
def list_trivial_fields_NhiKeyRotationReplacementKeyCreationQueuedEvent(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationReplacementKeyCreationQueuedEvent type """
    return (
        ds.NhiKeyRotationReplacementKeyCreationQueuedEvent.campaignAsyncOperationId,
    )
def list_trivial_user_fields_NhiKeyRotationReplacementKeyCreationQueuedEvent(ds: DSLSchema):
    """ List trivial fields of the NhiKeyRotationReplacementKeyCreationQueuedEvent type accessible to USER role """
    return (
        ds.NhiKeyRotationReplacementKeyCreationQueuedEvent.campaignAsyncOperationId,
    )
def list_trivial_fields_NhiKeyRotationReplacementKeyCreationAttemptFailedEvent(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationReplacementKeyCreationAttemptFailedEvent type """
    return (
        ds.NhiKeyRotationReplacementKeyCreationAttemptFailedEvent.errorMessage,
        ds.NhiKeyRotationReplacementKeyCreationAttemptFailedEvent.attempt,
    )
def list_trivial_user_fields_NhiKeyRotationReplacementKeyCreationAttemptFailedEvent(ds: DSLSchema):
    """ List trivial fields of the NhiKeyRotationReplacementKeyCreationAttemptFailedEvent type accessible to USER role """
    return (
        ds.NhiKeyRotationReplacementKeyCreationAttemptFailedEvent.errorMessage,
        ds.NhiKeyRotationReplacementKeyCreationAttemptFailedEvent.attempt,
    )
def list_trivial_fields_NhiKeyRotationCoolOffAdvancedManuallyEvent(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationCoolOffAdvancedManuallyEvent type """
    return (
        ds.NhiKeyRotationCoolOffAdvancedManuallyEvent.advancedById,
        ds.NhiKeyRotationCoolOffAdvancedManuallyEvent.advancedByEmail,
        ds.NhiKeyRotationCoolOffAdvancedManuallyEvent.reason,
        ds.NhiKeyRotationCoolOffAdvancedManuallyEvent.previousRevocationStatus,
        ds.NhiKeyRotationCoolOffAdvancedManuallyEvent.resultingRevocationStatus,
    )
def list_trivial_user_fields_NhiKeyRotationCoolOffAdvancedManuallyEvent(ds: DSLSchema):
    """ List trivial fields of the NhiKeyRotationCoolOffAdvancedManuallyEvent type accessible to USER role """
    return (
        ds.NhiKeyRotationCoolOffAdvancedManuallyEvent.advancedById,
        ds.NhiKeyRotationCoolOffAdvancedManuallyEvent.advancedByEmail,
        ds.NhiKeyRotationCoolOffAdvancedManuallyEvent.reason,
        ds.NhiKeyRotationCoolOffAdvancedManuallyEvent.previousRevocationStatus,
        ds.NhiKeyRotationCoolOffAdvancedManuallyEvent.resultingRevocationStatus,
    )
def list_trivial_fields_NhiKeyRotationOperationStep(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationOperationStep type """
    return (
        ds.NhiKeyRotationOperationStep.step,
        ds.NhiKeyRotationOperationStep.status,
        ds.NhiKeyRotationOperationStep.occurredAt,
        ds.NhiKeyRotationOperationStep.resourceType,
        ds.NhiKeyRotationOperationStep.resourceId,
        ds.NhiKeyRotationOperationStep.errorCode,
        ds.NhiKeyRotationOperationStep.errorMessage,
        ds.NhiKeyRotationOperationStep.tryNumber,
        ds.NhiKeyRotationOperationStep.sequence,
    )
def list_trivial_user_fields_NhiKeyRotationOperationStep(ds: DSLSchema):
    """ List trivial fields of the NhiKeyRotationOperationStep type accessible to USER role """
    return (
        ds.NhiKeyRotationOperationStep.step,
        ds.NhiKeyRotationOperationStep.status,
        ds.NhiKeyRotationOperationStep.occurredAt,
        ds.NhiKeyRotationOperationStep.resourceType,
        ds.NhiKeyRotationOperationStep.resourceId,
        ds.NhiKeyRotationOperationStep.errorCode,
        ds.NhiKeyRotationOperationStep.errorMessage,
        ds.NhiKeyRotationOperationStep.tryNumber,
        ds.NhiKeyRotationOperationStep.sequence,
    )
def list_trivial_fields_NhiKeyRotationOperationStepAttribute(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationOperationStepAttribute type """
    return (
        ds.NhiKeyRotationOperationStepAttribute.key,
        ds.NhiKeyRotationOperationStepAttribute.value,
    )
def list_trivial_user_fields_NhiKeyRotationOperationStepAttribute(ds: DSLSchema):
    """ List trivial fields of the NhiKeyRotationOperationStepAttribute type accessible to USER role """
    return (
        ds.NhiKeyRotationOperationStepAttribute.key,
        ds.NhiKeyRotationOperationStepAttribute.value,
    )
def list_trivial_fields_NhiKeyRotationDecisionRecordedEvent(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationDecisionRecordedEvent type """
    return (
        ds.NhiKeyRotationDecisionRecordedEvent.decision,
        ds.NhiKeyRotationDecisionRecordedEvent.decidedById,
        ds.NhiKeyRotationDecisionRecordedEvent.decidedByEmail,
        ds.NhiKeyRotationDecisionRecordedEvent.reason,
    )
def list_trivial_user_fields_NhiKeyRotationDecisionRecordedEvent(ds: DSLSchema):
    """ List trivial fields of the NhiKeyRotationDecisionRecordedEvent type accessible to USER role """
    return (
        ds.NhiKeyRotationDecisionRecordedEvent.decision,
        ds.NhiKeyRotationDecisionRecordedEvent.decidedById,
        ds.NhiKeyRotationDecisionRecordedEvent.decidedByEmail,
        ds.NhiKeyRotationDecisionRecordedEvent.reason,
    )
def list_trivial_fields_NhiKeyRotationDecommissionStartedEvent(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationDecommissionStartedEvent type """
    return (
        ds.NhiKeyRotationDecommissionStartedEvent.campaignAsyncOperationId,
    )
def list_trivial_user_fields_NhiKeyRotationDecommissionStartedEvent(ds: DSLSchema):
    """ List trivial fields of the NhiKeyRotationDecommissionStartedEvent type accessible to USER role """
    return (
        ds.NhiKeyRotationDecommissionStartedEvent.campaignAsyncOperationId,
    )
def list_trivial_fields_NhiKeyRotationDecommissionedEvent(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationDecommissionedEvent type """
    return (
        ds.NhiKeyRotationDecommissionedEvent.accessKeyExternalId,
    )
def list_trivial_user_fields_NhiKeyRotationDecommissionedEvent(ds: DSLSchema):
    """ List trivial fields of the NhiKeyRotationDecommissionedEvent type accessible to USER role """
    return (
        ds.NhiKeyRotationDecommissionedEvent.accessKeyExternalId,
    )
def list_trivial_fields_NhiKeyRotationDecommissionFailedEvent(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationDecommissionFailedEvent type """
    return (
        ds.NhiKeyRotationDecommissionFailedEvent.errorMessage,
        ds.NhiKeyRotationDecommissionFailedEvent.attempts,
    )
def list_trivial_user_fields_NhiKeyRotationDecommissionFailedEvent(ds: DSLSchema):
    """ List trivial fields of the NhiKeyRotationDecommissionFailedEvent type accessible to USER role """
    return (
        ds.NhiKeyRotationDecommissionFailedEvent.errorMessage,
        ds.NhiKeyRotationDecommissionFailedEvent.attempts,
    )
def list_trivial_fields_NhiKeyRotationDecommissionAttemptFailedEvent(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationDecommissionAttemptFailedEvent type """
    return (
        ds.NhiKeyRotationDecommissionAttemptFailedEvent.errorMessage,
        ds.NhiKeyRotationDecommissionAttemptFailedEvent.attempt,
    )
def list_trivial_user_fields_NhiKeyRotationDecommissionAttemptFailedEvent(ds: DSLSchema):
    """ List trivial fields of the NhiKeyRotationDecommissionAttemptFailedEvent type accessible to USER role """
    return (
        ds.NhiKeyRotationDecommissionAttemptFailedEvent.errorMessage,
        ds.NhiKeyRotationDecommissionAttemptFailedEvent.attempt,
    )
def list_trivial_fields_NhiKeyRotationExternallyRevokedEvent(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationExternallyRevokedEvent type """
    return (
        ds.NhiKeyRotationExternallyRevokedEvent.accessKeyExternalId,
    )
def list_trivial_user_fields_NhiKeyRotationExternallyRevokedEvent(ds: DSLSchema):
    """ List trivial fields of the NhiKeyRotationExternallyRevokedEvent type accessible to USER role """
    return (
        ds.NhiKeyRotationExternallyRevokedEvent.accessKeyExternalId,
    )
def list_trivial_fields_NhiKeyRotationDecommissionMarkClearedEvent(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationDecommissionMarkClearedEvent type """
    return (
        ds.NhiKeyRotationDecommissionMarkClearedEvent.clearedById,
        ds.NhiKeyRotationDecommissionMarkClearedEvent.clearedByEmail,
        ds.NhiKeyRotationDecommissionMarkClearedEvent.reason,
        ds.NhiKeyRotationDecommissionMarkClearedEvent.replacementKeyEnqueued,
    )
def list_trivial_user_fields_NhiKeyRotationDecommissionMarkClearedEvent(ds: DSLSchema):
    """ List trivial fields of the NhiKeyRotationDecommissionMarkClearedEvent type accessible to USER role """
    return (
        ds.NhiKeyRotationDecommissionMarkClearedEvent.clearedById,
        ds.NhiKeyRotationDecommissionMarkClearedEvent.clearedByEmail,
        ds.NhiKeyRotationDecommissionMarkClearedEvent.reason,
        ds.NhiKeyRotationDecommissionMarkClearedEvent.replacementKeyEnqueued,
    )
def list_trivial_fields_NhiKeyRotationsSummary(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationsSummary type """
    return (
        ds.NhiKeyRotationsSummary.totalCount,
        ds.NhiKeyRotationsSummary.markedForDecommissioningCount,
        ds.NhiKeyRotationsSummary.coolOffPeriodActiveCount,
        ds.NhiKeyRotationsSummary.pendingDecommissionDecisionCount,
        ds.NhiKeyRotationsSummary.oldKeyStillInUseCount,
        ds.NhiKeyRotationsSummary.decommissioningRejectedCount,
        ds.NhiKeyRotationsSummary.decommissionedCount,
        ds.NhiKeyRotationsSummary.rotationFailedCount,
        ds.NhiKeyRotationsSummary.rotationInProgressCount,
    )
def list_trivial_user_fields_NhiKeyRotationsSummary(ds: DSLSchema):
    """ List trivial fields of the NhiKeyRotationsSummary type accessible to USER role """
    return (
        ds.NhiKeyRotationsSummary.totalCount,
        ds.NhiKeyRotationsSummary.markedForDecommissioningCount,
        ds.NhiKeyRotationsSummary.coolOffPeriodActiveCount,
        ds.NhiKeyRotationsSummary.pendingDecommissionDecisionCount,
        ds.NhiKeyRotationsSummary.oldKeyStillInUseCount,
        ds.NhiKeyRotationsSummary.decommissioningRejectedCount,
        ds.NhiKeyRotationsSummary.decommissionedCount,
        ds.NhiKeyRotationsSummary.rotationFailedCount,
        ds.NhiKeyRotationsSummary.rotationInProgressCount,
    )
def list_trivial_fields_NhiKeyRotationFilterFacets(ds: DSLSchema):
    """ List all trivial fields of the NhiKeyRotationFilterFacets type """
    return (
    )
def list_trivial_fields_AccessReviewCampaignScope(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewCampaignScope type """
    return (
    )
def list_trivial_fields_AccessReviewScopeFilter(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewScopeFilter type """
    return (
    )
def list_trivial_fields_CampaignOptions(ds: DSLSchema):
    """ List all trivial fields of the CampaignOptions type """
    return (
    )

# End of file: andromeda/nonpublic/graph/campaign_service.proto

# File: andromeda/nonpublic/graph/sink_configuration.proto
def list_trivial_fields_SinkDetailsMessage(ds: DSLSchema):
    """ List all trivial fields of the SinkDetailsMessage type """
    return (
    )
def list_trivial_fields_SinkStatusMessage(ds: DSLSchema):
    """ List all trivial fields of the SinkStatusMessage type """
    return (
        ds.SinkStatusMessage.status,
        ds.SinkStatusMessage.errorMessage,
        ds.SinkStatusMessage.lastPublishedTime,
    )
def list_trivial_fields_SinkConfigurationMessage(ds: DSLSchema):
    """ List all trivial fields of the SinkConfigurationMessage type """
    return (
        ds.SinkConfigurationMessage.type,
    )
def list_trivial_fields_S3ServerConfigMessage(ds: DSLSchema):
    """ List all trivial fields of the S3ServerConfigMessage type """
    return (
        ds.S3ServerConfigMessage.enabled,
    )
def list_trivial_fields_SyslogServerConfigMessage(ds: DSLSchema):
    """ List all trivial fields of the SyslogServerConfigMessage type """
    return (
        ds.SyslogServerConfigMessage.host,
        ds.SyslogServerConfigMessage.port,
        ds.SyslogServerConfigMessage.protocol,
    )
def list_trivial_fields_RestEndpointConfigMessage(ds: DSLSchema):
    """ List all trivial fields of the RestEndpointConfigMessage type """
    return (
        ds.RestEndpointConfigMessage.url,
        ds.RestEndpointConfigMessage.method,
        ds.RestEndpointConfigMessage.timeoutSeconds,
        ds.RestEndpointConfigMessage.contentType,
    )
def list_trivial_fields_HeaderKeyValue(ds: DSLSchema):
    """ List all trivial fields of the HeaderKeyValue type """
    return (
        ds.HeaderKeyValue.key,
        ds.HeaderKeyValue.value,
    )

# End of file: andromeda/nonpublic/graph/sink_configuration.proto

# File: andromeda/nonpublic/graph/agent_onboarding.proto
def list_trivial_fields_AgentOnboardingAppRef(ds: DSLSchema):
    """ List all trivial fields of the AgentOnboardingAppRef type """
    return (
        ds.AgentOnboardingAppRef.applicationId,
        ds.AgentOnboardingAppRef.name,
    )
def list_trivial_fields_AgentOnboardingEquivalentApp(ds: DSLSchema):
    """ List all trivial fields of the AgentOnboardingEquivalentApp type """
    return (
        ds.AgentOnboardingEquivalentApp.discoveredApplicationId,
        ds.AgentOnboardingEquivalentApp.discoveredApplicationName,
        ds.AgentOnboardingEquivalentApp.onboardedApplicationId,
        ds.AgentOnboardingEquivalentApp.onboardedApplicationName,
        ds.AgentOnboardingEquivalentApp.source,
    )
def list_trivial_fields_AgentOnboardingReadiness(ds: DSLSchema):
    """ List all trivial fields of the AgentOnboardingReadiness type """
    return (
        ds.AgentOnboardingReadiness.state,
    )
def list_trivial_fields_AgentOnboardingRun(ds: DSLSchema):
    """ List all trivial fields of the AgentOnboardingRun type """
    return (
        ds.AgentOnboardingRun.workflowId,
        ds.AgentOnboardingRun.name,
        ds.AgentOnboardingRun.state,
        ds.AgentOnboardingRun.totalAgents,
        ds.AgentOnboardingRun.completedAgents,
        ds.AgentOnboardingRun.failedAgents,
        ds.AgentOnboardingRun.runningAgents,
        ds.AgentOnboardingRun.completionPercentage,
        ds.AgentOnboardingRun.startedAt,
        ds.AgentOnboardingRun.endedAt,
    )
def list_trivial_fields_AgentOnboardingTask(ds: DSLSchema):
    """ List all trivial fields of the AgentOnboardingTask type """
    return (
        ds.AgentOnboardingTask.taskId,
        ds.AgentOnboardingTask.agentId,
        ds.AgentOnboardingTask.status,
        ds.AgentOnboardingTask.message,
        ds.AgentOnboardingTask.retryCount,
        ds.AgentOnboardingTask.startedAt,
        ds.AgentOnboardingTask.endedAt,
    )
def list_trivial_fields_AgentOnboardingRunEdge(ds: DSLSchema):
    """ List all trivial fields of the AgentOnboardingRunEdge type """
    return (
    )
def list_trivial_fields_AgentOnboardingRunConnection(ds: DSLSchema):
    """ List all trivial fields of the AgentOnboardingRunConnection type """
    return (
    )
def list_trivial_fields_AgentOnboardingRunTaskEdge(ds: DSLSchema):
    """ List all trivial fields of the AgentOnboardingRunTaskEdge type """
    return (
    )
def list_trivial_fields_AgentOnboardingRunTaskConnection(ds: DSLSchema):
    """ List all trivial fields of the AgentOnboardingRunTaskConnection type """
    return (
    )

# End of file: andromeda/nonpublic/graph/agent_onboarding.proto

# File: andromeda/nonpublic/graph/location_service.proto
def list_trivial_fields_LocationsConnection(ds: DSLSchema):
    """ List all trivial fields of the LocationsConnection type """
    return (
    )
def list_trivial_fields_LocationEdge(ds: DSLSchema):
    """ List all trivial fields of the LocationEdge type """
    return (
    )
def list_trivial_fields_LocationNode(ds: DSLSchema):
    """ List all trivial fields of the LocationNode type """
    return (
        ds.LocationNode.city,
        ds.LocationNode.country,
        ds.LocationNode.locationStatus,
        ds.LocationNode.identityCount,
        ds.LocationNode.firstSeen,
        ds.LocationNode.lastSeen,
        ds.LocationNode.latitude,
        ds.LocationNode.longitude,
        ds.LocationNode.trustedIdentityCount,
    )
def list_trivial_fields_SupportedApiAccessCountry(ds: DSLSchema):
    """ List all trivial fields of the SupportedApiAccessCountry type """
    return (
        ds.SupportedApiAccessCountry.name,
        ds.SupportedApiAccessCountry.isoCode,
    )
def list_trivial_fields_SupportedApiAccessCountryEdge(ds: DSLSchema):
    """ List all trivial fields of the SupportedApiAccessCountryEdge type """
    return (
    )
def list_trivial_fields_SupportedApiAccessCountriesConnection(ds: DSLSchema):
    """ List all trivial fields of the SupportedApiAccessCountriesConnection type """
    return (
    )

# End of file: andromeda/nonpublic/graph/location_service.proto

# File: andromeda/nonpublic/graph/recommendation_type_config_service.proto
def list_trivial_fields_RecommendationTypeConfigConnection(ds: DSLSchema):
    """ List all trivial fields of the RecommendationTypeConfigConnection type """
    return (
    )
def list_trivial_fields_RecommendationTypeConfigEdge(ds: DSLSchema):
    """ List all trivial fields of the RecommendationTypeConfigEdge type """
    return (
    )
def list_trivial_fields_RecommendationTypeConfigNode(ds: DSLSchema):
    """ List all trivial fields of the RecommendationTypeConfigNode type """
    return (
        ds.RecommendationTypeConfigNode.id,
        ds.RecommendationTypeConfigNode.providerId,
        ds.RecommendationTypeConfigNode.type,
        ds.RecommendationTypeConfigNode.state,
        ds.RecommendationTypeConfigNode.createdAt,
        ds.RecommendationTypeConfigNode.canBeEnabled,
    )

# End of file: andromeda/nonpublic/graph/recommendation_type_config_service.proto

# File: andromeda/nonpublic/graph/andromeda_agent_gateway.proto
def list_trivial_fields_AgentGatewayEdge(ds: DSLSchema):
    """ List all trivial fields of the AgentGatewayEdge type """
    return (
    )
def list_trivial_fields_AgentGatewaysConnection(ds: DSLSchema):
    """ List all trivial fields of the AgentGatewaysConnection type """
    return (
    )
def list_trivial_fields_AgentGateway(ds: DSLSchema):
    """ List all trivial fields of the AgentGateway type """
    return (
        ds.AgentGateway.id,
        ds.AgentGateway.name,
        ds.AgentGateway.region,
        ds.AgentGateway.createdAt,
        ds.AgentGateway.updatedAt,
        ds.AgentGateway.gatewayUrl,
        ds.AgentGateway.hostname,
        ds.AgentGateway.status,
        ds.AgentGateway.lastCheckedAt,
        ds.AgentGateway.lastConnectedAt,
        ds.AgentGateway.agentGatewayProfileId,
        ds.AgentGateway.agentGatewayProfileName,
        ds.AgentGateway.managementMode,
        ds.AgentGateway.location,
        ds.AgentGateway.enrollmentTokenExpiresAt,
        ds.AgentGateway.enrollmentStatus,
    )
def list_trivial_user_fields_AgentGateway(ds: DSLSchema):
    """ List trivial fields of the AgentGateway type accessible to USER role """
    return (
        ds.AgentGateway.status,
        ds.AgentGateway.lastCheckedAt,
        ds.AgentGateway.lastConnectedAt,
        ds.AgentGateway.agentGatewayProfileId,
        ds.AgentGateway.agentGatewayProfileName,
        ds.AgentGateway.managementMode,
        ds.AgentGateway.location,
        ds.AgentGateway.enrollmentTokenExpiresAt,
        ds.AgentGateway.enrollmentStatus,
    )
def list_trivial_fields_AgentGatewayStatusEdge(ds: DSLSchema):
    """ List all trivial fields of the AgentGatewayStatusEdge type """
    return (
    )
def list_trivial_fields_AgentGatewayStatusesConnection(ds: DSLSchema):
    """ List all trivial fields of the AgentGatewayStatusesConnection type """
    return (
    )
def list_trivial_fields_AgentGatewayStatusPayload(ds: DSLSchema):
    """ List all trivial fields of the AgentGatewayStatusPayload type """
    return (
        ds.AgentGatewayStatusPayload.agentGatewayId,
        ds.AgentGatewayStatusPayload.status,
        ds.AgentGatewayStatusPayload.lastCheckedAt,
        ds.AgentGatewayStatusPayload.lastConnectedAt,
    )

# End of file: andromeda/nonpublic/graph/andromeda_agent_gateway.proto

# File: andromeda/nonpublic/graph/jml_service.proto
def list_trivial_fields_RunJmlRuleActionReferenceRuntime(ds: DSLSchema):
    """ List all trivial fields of the RunJmlRuleActionReferenceRuntime type """
    return (
        ds.RunJmlRuleActionReferenceRuntime.jmlRuleId,
        ds.RunJmlRuleActionReferenceRuntime.enabled,
    )
def list_trivial_fields_JmlActionSpecificationData(ds: DSLSchema):
    """ List all trivial fields of the JmlActionSpecificationData type """
    return (
    )
def list_trivial_fields_JmlRuleActionData(ds: DSLSchema):
    """ List all trivial fields of the JmlRuleActionData type """
    return (
        ds.JmlRuleActionData.type,
    )
def list_trivial_fields_JmlRuleActionEdge(ds: DSLSchema):
    """ List all trivial fields of the JmlRuleActionEdge type """
    return (
    )
def list_trivial_fields_JmlRuleActionConnection(ds: DSLSchema):
    """ List all trivial fields of the JmlRuleActionConnection type """
    return (
    )
def list_trivial_fields_JmlRule(ds: DSLSchema):
    """ List all trivial fields of the JmlRule type """
    return (
        ds.JmlRule.id,
        ds.JmlRule.name,
        ds.JmlRule.description,
        ds.JmlRule.enabled,
        ds.JmlRule.updatedAt,
    )
def list_trivial_fields_JmlRuleEdge(ds: DSLSchema):
    """ List all trivial fields of the JmlRuleEdge type """
    return (
    )
def list_trivial_fields_JmlRuleConnection(ds: DSLSchema):
    """ List all trivial fields of the JmlRuleConnection type """
    return (
    )
def list_trivial_fields_JmlTrigger(ds: DSLSchema):
    """ List all trivial fields of the JmlTrigger type """
    return (
        ds.JmlTrigger.triggerTypes,
        ds.JmlTrigger.eventTypes,
    )
def list_trivial_fields_JmlPolicyRuleReference(ds: DSLSchema):
    """ List all trivial fields of the JmlPolicyRuleReference type """
    return (
        ds.JmlPolicyRuleReference.jmlRuleId,
        ds.JmlPolicyRuleReference.enabled,
    )
def list_trivial_fields_JmlPolicy(ds: DSLSchema):
    """ List all trivial fields of the JmlPolicy type """
    return (
        ds.JmlPolicy.id,
        ds.JmlPolicy.name,
        ds.JmlPolicy.description,
        ds.JmlPolicy.enabled,
        ds.JmlPolicy.updatedAt,
        ds.JmlPolicy.lastJmlPolicyRuntimeId,
    )
def list_trivial_fields_JmlPolicyEdge(ds: DSLSchema):
    """ List all trivial fields of the JmlPolicyEdge type """
    return (
    )
def list_trivial_fields_JmlPolicyConnection(ds: DSLSchema):
    """ List all trivial fields of the JmlPolicyConnection type """
    return (
    )
def list_trivial_fields_JmlPolicyRuntimeConnection(ds: DSLSchema):
    """ List all trivial fields of the JmlPolicyRuntimeConnection type """
    return (
    )
def list_trivial_fields_JmlPolicyRuntimeEdge(ds: DSLSchema):
    """ List all trivial fields of the JmlPolicyRuntimeEdge type """
    return (
    )
def list_trivial_fields_JmlRuleRuntimeConnection(ds: DSLSchema):
    """ List all trivial fields of the JmlRuleRuntimeConnection type """
    return (
    )
def list_trivial_fields_TriggerSpecificationNode(ds: DSLSchema):
    """ List all trivial fields of the TriggerSpecificationNode type """
    return (
        ds.TriggerSpecificationNode.eventType,
        ds.TriggerSpecificationNode.providerId,
        ds.TriggerSpecificationNode.userId,
        ds.TriggerSpecificationNode.identityId,
        ds.TriggerSpecificationNode.triggerType,
        ds.TriggerSpecificationNode.isMockUser,
    )
def list_trivial_fields_MockUserAttributeNode(ds: DSLSchema):
    """ List all trivial fields of the MockUserAttributeNode type """
    return (
        ds.MockUserAttributeNode.key,
        ds.MockUserAttributeNode.value,
    )
def list_trivial_fields_ChangedAttributeNode(ds: DSLSchema):
    """ List all trivial fields of the ChangedAttributeNode type """
    return (
        ds.ChangedAttributeNode.name,
        ds.ChangedAttributeNode.oldValue,
        ds.ChangedAttributeNode.newValue,
    )
def list_trivial_fields_JmlPolicyRuntimeNode(ds: DSLSchema):
    """ List all trivial fields of the JmlPolicyRuntimeNode type """
    return (
        ds.JmlPolicyRuntimeNode.id,
        ds.JmlPolicyRuntimeNode.jmlPolicyId,
        ds.JmlPolicyRuntimeNode.isDryRun,
    )
def list_trivial_user_fields_JmlPolicyRuntimeNode(ds: DSLSchema):
    """ List trivial fields of the JmlPolicyRuntimeNode type accessible to USER role """
    return (
        ds.JmlPolicyRuntimeNode.isDryRun,
    )
def list_trivial_fields_JmlPolicyRuntimeSummary(ds: DSLSchema):
    """ List all trivial fields of the JmlPolicyRuntimeSummary type """
    return (
        ds.JmlPolicyRuntimeSummary.totalActionCount,
    )
def list_trivial_fields_JmlPolicyRuntimeActionStatusSummary(ds: DSLSchema):
    """ List all trivial fields of the JmlPolicyRuntimeActionStatusSummary type """
    return (
        ds.JmlPolicyRuntimeActionStatusSummary.status,
        ds.JmlPolicyRuntimeActionStatusSummary.count,
    )
def list_trivial_fields_JmlPolicyRuntimeRuleStatusSummary(ds: DSLSchema):
    """ List all trivial fields of the JmlPolicyRuntimeRuleStatusSummary type """
    return (
        ds.JmlPolicyRuntimeRuleStatusSummary.status,
        ds.JmlPolicyRuntimeRuleStatusSummary.count,
    )
def list_trivial_fields_JmlRuleRuntimeEdge(ds: DSLSchema):
    """ List all trivial fields of the JmlRuleRuntimeEdge type """
    return (
    )
def list_trivial_fields_JmlRuleRuntimeNode(ds: DSLSchema):
    """ List all trivial fields of the JmlRuleRuntimeNode type """
    return (
        ds.JmlRuleRuntimeNode.id,
        ds.JmlRuleRuntimeNode.jmlRuleId,
        ds.JmlRuleRuntimeNode.ruleEvaluationStatus,
        ds.JmlRuleRuntimeNode.ruleEvaluationReason,
    )
def list_trivial_fields_JmlActionRuntimeConnection(ds: DSLSchema):
    """ List all trivial fields of the JmlActionRuntimeConnection type """
    return (
    )
def list_trivial_fields_JmlActionRuntimeEdge(ds: DSLSchema):
    """ List all trivial fields of the JmlActionRuntimeEdge type """
    return (
    )
def list_trivial_fields_DeactivateUserInProviderActionRuntime(ds: DSLSchema):
    """ List all trivial fields of the DeactivateUserInProviderActionRuntime type """
    return (
        ds.DeactivateUserInProviderActionRuntime.providerId,
    )
def list_trivial_fields_DeleteUserInProviderActionRuntime(ds: DSLSchema):
    """ List all trivial fields of the DeleteUserInProviderActionRuntime type """
    return (
        ds.DeleteUserInProviderActionRuntime.providerId,
    )
def list_trivial_fields_ValidateUserSyncInProvidersActionRuntime(ds: DSLSchema):
    """ List all trivial fields of the ValidateUserSyncInProvidersActionRuntime type """
    return (
        ds.ValidateUserSyncInProvidersActionRuntime.providerIds,
    )
def list_trivial_fields_JmlProviderSelectionConfigurationRuntime(ds: DSLSchema):
    """ List all trivial fields of the JmlProviderSelectionConfigurationRuntime type """
    return (
        ds.JmlProviderSelectionConfigurationRuntime.excludedProviderIds,
    )
def list_trivial_user_fields_JmlProviderSelectionConfigurationRuntime(ds: DSLSchema):
    """ List trivial fields of the JmlProviderSelectionConfigurationRuntime type accessible to USER role """
    return (
        ds.JmlProviderSelectionConfigurationRuntime.excludedProviderIds,
    )
def list_trivial_fields_SystemPolicyRunPreCheckActionRuntime(ds: DSLSchema):
    """ List all trivial fields of the SystemPolicyRunPreCheckActionRuntime type """
    return (
        ds.SystemPolicyRunPreCheckActionRuntime.enabled,
    )
def list_trivial_fields_CreateStandingAssignmentUsingAccessBundleActionRuntime(ds: DSLSchema):
    """ List all trivial fields of the CreateStandingAssignmentUsingAccessBundleActionRuntime type """
    return (
        ds.CreateStandingAssignmentUsingAccessBundleActionRuntime.accessBundleId,
        ds.CreateStandingAssignmentUsingAccessBundleActionRuntime.overrideProfileId,
        ds.CreateStandingAssignmentUsingAccessBundleActionRuntime.justification,
    )
def list_trivial_fields_RunJmlRulesActionRuntime(ds: DSLSchema):
    """ List all trivial fields of the RunJmlRulesActionRuntime type """
    return (
    )
def list_trivial_fields_CreateUserInProviderActionRuntime(ds: DSLSchema):
    """ List all trivial fields of the CreateUserInProviderActionRuntime type """
    return (
        ds.CreateUserInProviderActionRuntime.providerId,
        ds.CreateUserInProviderActionRuntime.resolvedUsername,
    )
def list_trivial_user_fields_CreateUserInProviderActionRuntime(ds: DSLSchema):
    """ List trivial fields of the CreateUserInProviderActionRuntime type accessible to USER role """
    return (
        ds.CreateUserInProviderActionRuntime.resolvedUsername,
    )
def list_trivial_fields_UpdateUserInProviderActionRuntime(ds: DSLSchema):
    """ List all trivial fields of the UpdateUserInProviderActionRuntime type """
    return (
        ds.UpdateUserInProviderActionRuntime.providerId,
    )
def list_trivial_fields_SendNotificationActionRuntime(ds: DSLSchema):
    """ List all trivial fields of the SendNotificationActionRuntime type """
    return (
        ds.SendNotificationActionRuntime.resolvedRecipientEmails,
    )
def list_trivial_user_fields_SendNotificationActionRuntime(ds: DSLSchema):
    """ List trivial fields of the SendNotificationActionRuntime type accessible to USER role """
    return (
        ds.SendNotificationActionRuntime.resolvedRecipientEmails,
    )
def list_trivial_fields_ActivateUserInProviderActionRuntime(ds: DSLSchema):
    """ List all trivial fields of the ActivateUserInProviderActionRuntime type """
    return (
        ds.ActivateUserInProviderActionRuntime.providerId,
    )
def list_trivial_fields_DeactivateAllUsersActionRuntime(ds: DSLSchema):
    """ List all trivial fields of the DeactivateAllUsersActionRuntime type """
    return (
        ds.DeactivateAllUsersActionRuntime.enabled,
    )
def list_trivial_fields_RevokeAllGroupMembershipsActionRuntime(ds: DSLSchema):
    """ List all trivial fields of the RevokeAllGroupMembershipsActionRuntime type """
    return (
        ds.RevokeAllGroupMembershipsActionRuntime.enabled,
    )
def list_trivial_fields_RevokeAllAccessBundleAssignmentsActionRuntime(ds: DSLSchema):
    """ List all trivial fields of the RevokeAllAccessBundleAssignmentsActionRuntime type """
    return (
        ds.RevokeAllAccessBundleAssignmentsActionRuntime.enabled,
    )
def list_trivial_fields_RevokeAllApplicationAssignmentsActionRuntime(ds: DSLSchema):
    """ List all trivial fields of the RevokeAllApplicationAssignmentsActionRuntime type """
    return (
        ds.RevokeAllApplicationAssignmentsActionRuntime.enabled,
    )
def list_trivial_fields_RevokeAllRoleAssignmentsActionRuntime(ds: DSLSchema):
    """ List all trivial fields of the RevokeAllRoleAssignmentsActionRuntime type """
    return (
        ds.RevokeAllRoleAssignmentsActionRuntime.enabled,
    )
def list_trivial_fields_RevokeGroupMembershipActionRuntime(ds: DSLSchema):
    """ List all trivial fields of the RevokeGroupMembershipActionRuntime type """
    return (
        ds.RevokeGroupMembershipActionRuntime.providerId,
        ds.RevokeGroupMembershipActionRuntime.userId,
        ds.RevokeGroupMembershipActionRuntime.scopeId,
        ds.RevokeGroupMembershipActionRuntime.scopeType,
        ds.RevokeGroupMembershipActionRuntime.groupId,
    )
def list_trivial_fields_RevokeApplicationAssignmentActionRuntime(ds: DSLSchema):
    """ List all trivial fields of the RevokeApplicationAssignmentActionRuntime type """
    return (
        ds.RevokeApplicationAssignmentActionRuntime.userId,
        ds.RevokeApplicationAssignmentActionRuntime.providerId,
    )
def list_trivial_fields_RevokeRoleAssignmentActionRuntime(ds: DSLSchema):
    """ List all trivial fields of the RevokeRoleAssignmentActionRuntime type """
    return (
        ds.RevokeRoleAssignmentActionRuntime.providerId,
        ds.RevokeRoleAssignmentActionRuntime.userId,
        ds.RevokeRoleAssignmentActionRuntime.scopeId,
        ds.RevokeRoleAssignmentActionRuntime.scopeType,
        ds.RevokeRoleAssignmentActionRuntime.roleId,
    )
def list_trivial_fields_RevokeAccessBundleAssignmentActionRuntime(ds: DSLSchema):
    """ List all trivial fields of the RevokeAccessBundleAssignmentActionRuntime type """
    return (
        ds.RevokeAccessBundleAssignmentActionRuntime.accessRequestId,
        ds.RevokeAccessBundleAssignmentActionRuntime.accessRequestTransactionId,
    )
def list_trivial_fields_MicrosoftLicenseSelectionRuntime(ds: DSLSchema):
    """ List all trivial fields of the MicrosoftLicenseSelectionRuntime type """
    return (
        ds.MicrosoftLicenseSelectionRuntime.licenseId,
        ds.MicrosoftLicenseSelectionRuntime.disabledPlanIds,
    )
def list_trivial_fields_AssignMicrosoftLicenseActionRuntime(ds: DSLSchema):
    """ List all trivial fields of the AssignMicrosoftLicenseActionRuntime type """
    return (
        ds.AssignMicrosoftLicenseActionRuntime.providerId,
        ds.AssignMicrosoftLicenseActionRuntime.usageLocation,
    )
def list_trivial_fields_RevokeAllMicrosoftLicensesActionRuntime(ds: DSLSchema):
    """ List all trivial fields of the RevokeAllMicrosoftLicensesActionRuntime type """
    return (
        ds.RevokeAllMicrosoftLicensesActionRuntime.enabled,
    )
def list_trivial_fields_RevokeMicrosoftLicenseActionRuntime(ds: DSLSchema):
    """ List all trivial fields of the RevokeMicrosoftLicenseActionRuntime type """
    return (
        ds.RevokeMicrosoftLicenseActionRuntime.providerId,
        ds.RevokeMicrosoftLicenseActionRuntime.userId,
        ds.RevokeMicrosoftLicenseActionRuntime.licenseId,
        ds.RevokeMicrosoftLicenseActionRuntime.disabledPlanIds,
    )
def list_trivial_fields_CustomWebhookActionRuntime(ds: DSLSchema):
    """ List all trivial fields of the CustomWebhookActionRuntime type """
    return (
    )
def list_trivial_fields_TriggerJoinerPolicyActionRuntime(ds: DSLSchema):
    """ List all trivial fields of the TriggerJoinerPolicyActionRuntime type """
    return (
        ds.TriggerJoinerPolicyActionRuntime.jmlPolicyId,
    )
def list_trivial_user_fields_TriggerJoinerPolicyActionRuntime(ds: DSLSchema):
    """ List trivial fields of the TriggerJoinerPolicyActionRuntime type accessible to USER role """
    return (
        ds.TriggerJoinerPolicyActionRuntime.jmlPolicyId,
    )
def list_trivial_fields_TriggerIdentityCampaignActionRuntime(ds: DSLSchema):
    """ List all trivial fields of the TriggerIdentityCampaignActionRuntime type """
    return (
        ds.TriggerIdentityCampaignActionRuntime.campaignTemplateId,
        ds.TriggerIdentityCampaignActionRuntime.completionDays,
        ds.TriggerIdentityCampaignActionRuntime.timezone,
    )
def list_trivial_user_fields_TriggerIdentityCampaignActionRuntime(ds: DSLSchema):
    """ List trivial fields of the TriggerIdentityCampaignActionRuntime type accessible to USER role """
    return (
        ds.TriggerIdentityCampaignActionRuntime.campaignTemplateId,
        ds.TriggerIdentityCampaignActionRuntime.completionDays,
        ds.TriggerIdentityCampaignActionRuntime.timezone,
    )
def list_trivial_fields_JmlActionRuntimeNode(ds: DSLSchema):
    """ List all trivial fields of the JmlActionRuntimeNode type """
    return (
        ds.JmlActionRuntimeNode.id,
        ds.JmlActionRuntimeNode.userId,
        ds.JmlActionRuntimeNode.actionType,
        ds.JmlActionRuntimeNode.dependsOnRuleRuntimeIds,
        ds.JmlActionRuntimeNode.status,
        ds.JmlActionRuntimeNode.startedAt,
        ds.JmlActionRuntimeNode.completedAt,
        ds.JmlActionRuntimeNode.parentJmlRuleId,
        ds.JmlActionRuntimeNode.isSystemEvent,
        ds.JmlActionRuntimeNode.scheduledAt,
        ds.JmlActionRuntimeNode.identityId,
        ds.JmlActionRuntimeNode.attemptCount,
        ds.JmlActionRuntimeNode.skipReason,
    )
def list_trivial_user_fields_JmlActionRuntimeNode(ds: DSLSchema):
    """ List trivial fields of the JmlActionRuntimeNode type accessible to USER role """
    return (
        ds.JmlActionRuntimeNode.isSystemEvent,
        ds.JmlActionRuntimeNode.scheduledAt,
        ds.JmlActionRuntimeNode.identityId,
        ds.JmlActionRuntimeNode.attemptCount,
        ds.JmlActionRuntimeNode.skipReason,
    )
def list_trivial_fields_TriggerIdentityCampaignActionRuntimeOutput(ds: DSLSchema):
    """ List all trivial fields of the TriggerIdentityCampaignActionRuntimeOutput type """
    return (
        ds.TriggerIdentityCampaignActionRuntimeOutput.campaignInstanceId,
    )
def list_trivial_fields_UpdateUserInProviderActionRuntimeOutput(ds: DSLSchema):
    """ List all trivial fields of the UpdateUserInProviderActionRuntimeOutput type """
    return (
        ds.UpdateUserInProviderActionRuntimeOutput.userId,
        ds.UpdateUserInProviderActionRuntimeOutput.externalId,
        ds.UpdateUserInProviderActionRuntimeOutput.updatedAt,
    )
def list_trivial_fields_CreateUserInProviderActionRuntimeOutput(ds: DSLSchema):
    """ List all trivial fields of the CreateUserInProviderActionRuntimeOutput type """
    return (
        ds.CreateUserInProviderActionRuntimeOutput.userId,
        ds.CreateUserInProviderActionRuntimeOutput.externalId,
        ds.CreateUserInProviderActionRuntimeOutput.createdAt,
    )
def list_trivial_fields_CreateStandingAssignmentUsingAccessBundleActionRuntimeOutput(ds: DSLSchema):
    """ List all trivial fields of the CreateStandingAssignmentUsingAccessBundleActionRuntimeOutput type """
    return (
    )
def list_trivial_fields_RevokeAllGroupMembershipsActionRuntimeOutput(ds: DSLSchema):
    """ List all trivial fields of the RevokeAllGroupMembershipsActionRuntimeOutput type """
    return (
        ds.RevokeAllGroupMembershipsActionRuntimeOutput.plannedCount,
        ds.RevokeAllGroupMembershipsActionRuntimeOutput.excludedCount,
    )
def list_trivial_user_fields_RevokeAllGroupMembershipsActionRuntimeOutput(ds: DSLSchema):
    """ List trivial fields of the RevokeAllGroupMembershipsActionRuntimeOutput type accessible to USER role """
    return (
        ds.RevokeAllGroupMembershipsActionRuntimeOutput.plannedCount,
        ds.RevokeAllGroupMembershipsActionRuntimeOutput.excludedCount,
    )
def list_trivial_fields_RevokeAllRoleAssignmentsActionRuntimeOutput(ds: DSLSchema):
    """ List all trivial fields of the RevokeAllRoleAssignmentsActionRuntimeOutput type """
    return (
        ds.RevokeAllRoleAssignmentsActionRuntimeOutput.plannedCount,
    )
def list_trivial_user_fields_RevokeAllRoleAssignmentsActionRuntimeOutput(ds: DSLSchema):
    """ List trivial fields of the RevokeAllRoleAssignmentsActionRuntimeOutput type accessible to USER role """
    return (
        ds.RevokeAllRoleAssignmentsActionRuntimeOutput.plannedCount,
    )
def list_trivial_fields_RevokeAllApplicationAssignmentsActionRuntimeOutput(ds: DSLSchema):
    """ List all trivial fields of the RevokeAllApplicationAssignmentsActionRuntimeOutput type """
    return (
        ds.RevokeAllApplicationAssignmentsActionRuntimeOutput.plannedCount,
    )
def list_trivial_user_fields_RevokeAllApplicationAssignmentsActionRuntimeOutput(ds: DSLSchema):
    """ List trivial fields of the RevokeAllApplicationAssignmentsActionRuntimeOutput type accessible to USER role """
    return (
        ds.RevokeAllApplicationAssignmentsActionRuntimeOutput.plannedCount,
    )
def list_trivial_fields_RevokeAllAccessBundleAssignmentsActionRuntimeOutput(ds: DSLSchema):
    """ List all trivial fields of the RevokeAllAccessBundleAssignmentsActionRuntimeOutput type """
    return (
        ds.RevokeAllAccessBundleAssignmentsActionRuntimeOutput.plannedCount,
    )
def list_trivial_user_fields_RevokeAllAccessBundleAssignmentsActionRuntimeOutput(ds: DSLSchema):
    """ List trivial fields of the RevokeAllAccessBundleAssignmentsActionRuntimeOutput type accessible to USER role """
    return (
        ds.RevokeAllAccessBundleAssignmentsActionRuntimeOutput.plannedCount,
    )
def list_trivial_fields_DeactivateAllUsersActionRuntimeOutput(ds: DSLSchema):
    """ List all trivial fields of the DeactivateAllUsersActionRuntimeOutput type """
    return (
        ds.DeactivateAllUsersActionRuntimeOutput.plannedCount,
        ds.DeactivateAllUsersActionRuntimeOutput.providerIds,
    )
def list_trivial_user_fields_DeactivateAllUsersActionRuntimeOutput(ds: DSLSchema):
    """ List trivial fields of the DeactivateAllUsersActionRuntimeOutput type accessible to USER role """
    return (
        ds.DeactivateAllUsersActionRuntimeOutput.plannedCount,
        ds.DeactivateAllUsersActionRuntimeOutput.providerIds,
    )

# End of file: andromeda/nonpublic/graph/jml_service.proto

# File: andromeda/nonpublic/graph/models/owners.proto
def list_trivial_fields_SuggestionDiscoveryDetails(ds: DSLSchema):
    """ List all trivial fields of the SuggestionDiscoveryDetails type """
    return (
        ds.SuggestionDiscoveryDetails.discoveryType,
        ds.SuggestionDiscoveryDetails.suggestionReason,
    )

# End of file: andromeda/nonpublic/graph/models/owners.proto

# File: andromeda/nonpublic/graph/models/event_evidence.proto
def list_trivial_fields_EvidenceConnection(ds: DSLSchema):
    """ List all trivial fields of the EvidenceConnection type """
    return (
    )
def list_trivial_fields_EvidenceEdge(ds: DSLSchema):
    """ List all trivial fields of the EvidenceEdge type """
    return (
    )
def list_trivial_fields_RoleUsageEvidence(ds: DSLSchema):
    """ List all trivial fields of the RoleUsageEvidence type """
    return (
        ds.RoleUsageEvidence.tenantId,
        ds.RoleUsageEvidence.providerId,
        ds.RoleUsageEvidence.scopeType,
        ds.RoleUsageEvidence.scopeId,
        ds.RoleUsageEvidence.identityId,
        ds.RoleUsageEvidence.policyId,
        ds.RoleUsageEvidence.anomalyTimestamp,
        ds.RoleUsageEvidence.actualValue,
        ds.RoleUsageEvidence.unusualActionsCount,
        ds.RoleUsageEvidence.newActionsCount,
        ds.RoleUsageEvidence.expectedActionsCount,
        ds.RoleUsageEvidence.unusualAccessLevels,
        ds.RoleUsageEvidence.scopeSensitive,
        ds.RoleUsageEvidence.scopeCriticality,
        ds.RoleUsageEvidence.evidenceSummary,
        ds.RoleUsageEvidence.anomalyMetadata,
        ds.RoleUsageEvidence.userId,
    )
def list_trivial_fields_RoleUsageTimeseriesDataPoint(ds: DSLSchema):
    """ List all trivial fields of the RoleUsageTimeseriesDataPoint type """
    return (
        ds.RoleUsageTimeseriesDataPoint.date,
        ds.RoleUsageTimeseriesDataPoint.value,
    )
def list_trivial_fields_ExpectedRange(ds: DSLSchema):
    """ List all trivial fields of the ExpectedRange type """
    return (
        ds.ExpectedRange.minValue,
        ds.ExpectedRange.maxValue,
    )
def list_trivial_fields_ActionDetail(ds: DSLSchema):
    """ List all trivial fields of the ActionDetail type """
    return (
        ds.ActionDetail.permission,
        ds.ActionDetail.accessLevel,
        ds.ActionDetail.riskScore,
        ds.ActionDetail.riskLevel,
        ds.ActionDetail.usageCount,
    )
def list_trivial_fields_TopUnusualActionsConnection(ds: DSLSchema):
    """ List all trivial fields of the TopUnusualActionsConnection type """
    return (
    )
def list_trivial_fields_TopUnusualActionsEdge(ds: DSLSchema):
    """ List all trivial fields of the TopUnusualActionsEdge type """
    return (
    )
def list_trivial_fields_TopNewActionsConnection(ds: DSLSchema):
    """ List all trivial fields of the TopNewActionsConnection type """
    return (
    )
def list_trivial_fields_TopNewActionsEdge(ds: DSLSchema):
    """ List all trivial fields of the TopNewActionsEdge type """
    return (
    )
def list_trivial_fields_TopExpectedActionsConnection(ds: DSLSchema):
    """ List all trivial fields of the TopExpectedActionsConnection type """
    return (
    )
def list_trivial_fields_TopExpectedActionsEdge(ds: DSLSchema):
    """ List all trivial fields of the TopExpectedActionsEdge type """
    return (
    )
def list_trivial_fields_RoleUsageTimeseriesDataConnection(ds: DSLSchema):
    """ List all trivial fields of the RoleUsageTimeseriesDataConnection type """
    return (
    )
def list_trivial_fields_RoleUsageTimeseriesDataEdge(ds: DSLSchema):
    """ List all trivial fields of the RoleUsageTimeseriesDataEdge type """
    return (
    )
def list_trivial_fields_UnusualTravelEvidence(ds: DSLSchema):
    """ List all trivial fields of the UnusualTravelEvidence type """
    return (
        ds.UnusualTravelEvidence.tenantId,
        ds.UnusualTravelEvidence.identityId,
        ds.UnusualTravelEvidence.untrustedCountriesCount,
        ds.UnusualTravelEvidence.providerTypes,
        ds.UnusualTravelEvidence.evidenceSummary,
    )
def list_trivial_fields_LocationDetail(ds: DSLSchema):
    """ List all trivial fields of the LocationDetail type """
    return (
        ds.LocationDetail.city,
        ds.LocationDetail.country,
        ds.LocationDetail.trustLevel,
    )
def list_trivial_fields_TrustedLocationsConnection(ds: DSLSchema):
    """ List all trivial fields of the TrustedLocationsConnection type """
    return (
    )
def list_trivial_fields_TrustedLocationsEdge(ds: DSLSchema):
    """ List all trivial fields of the TrustedLocationsEdge type """
    return (
    )
def list_trivial_fields_UntrustedLocationsConnection(ds: DSLSchema):
    """ List all trivial fields of the UntrustedLocationsConnection type """
    return (
    )
def list_trivial_fields_UntrustedLocationsEdge(ds: DSLSchema):
    """ List all trivial fields of the UntrustedLocationsEdge type """
    return (
    )
def list_trivial_fields_UnusualTravelAndErrorDetails(ds: DSLSchema):
    """ List all trivial fields of the UnusualTravelAndErrorDetails type """
    return (
        ds.UnusualTravelAndErrorDetails.erroredCountriesCount,
        ds.UnusualTravelAndErrorDetails.erroredCountries,
        ds.UnusualTravelAndErrorDetails.anomalyMetadata,
    )
def list_trivial_fields_AccountTakeoverEvidence(ds: DSLSchema):
    """ List all trivial fields of the AccountTakeoverEvidence type """
    return (
        ds.AccountTakeoverEvidence.tenantId,
        ds.AccountTakeoverEvidence.identityId,
        ds.AccountTakeoverEvidence.identityName,
        ds.AccountTakeoverEvidence.detectionTime,
        ds.AccountTakeoverEvidence.queryDate,
        ds.AccountTakeoverEvidence.evidenceSummary,
    )
def list_trivial_fields_ExternalRiskEvidence(ds: DSLSchema):
    """ List all trivial fields of the ExternalRiskEvidence type """
    return (
        ds.ExternalRiskEvidence.source,
        ds.ExternalRiskEvidence.reference,
        ds.ExternalRiskEvidence.status,
        ds.ExternalRiskEvidence.firstSeen,
        ds.ExternalRiskEvidence.resolvedReason,
        ds.ExternalRiskEvidence.identityId,
        ds.ExternalRiskEvidence.deviceId,
        ds.ExternalRiskEvidence.falconAid,
        ds.ExternalRiskEvidence.hostname,
        ds.ExternalRiskEvidence.alertName,
        ds.ExternalRiskEvidence.alertSeverity,
        ds.ExternalRiskEvidence.alertStatus,
        ds.ExternalRiskEvidence.score,
        ds.ExternalRiskEvidence.level,
        ds.ExternalRiskEvidence.evidenceSummary,
        ds.ExternalRiskEvidence.raisedToHighAt,
        ds.ExternalRiskEvidence.sourceDetails,
    )
def list_trivial_fields_ErroredCountryInfo(ds: DSLSchema):
    """ List all trivial fields of the ErroredCountryInfo type """
    return (
        ds.ErroredCountryInfo.country,
        ds.ErroredCountryInfo.errorLogsCount,
        ds.ErroredCountryInfo.listOfTopCities,
        ds.ErroredCountryInfo.listOfTopErrors,
        ds.ErroredCountryInfo.listOfTopErroredActions,
        ds.ErroredCountryInfo.listOfTopProviders,
        ds.ErroredCountryInfo.listOfTopIps,
        ds.ErroredCountryInfo.listOfTopNonErroredActions,
        ds.ErroredCountryInfo.citiesCount,
        ds.ErroredCountryInfo.errorsCount,
        ds.ErroredCountryInfo.erroredActionsCount,
        ds.ErroredCountryInfo.providersCount,
        ds.ErroredCountryInfo.ipsCount,
        ds.ErroredCountryInfo.nonErroredActionsCount,
    )

# End of file: andromeda/nonpublic/graph/models/event_evidence.proto

# File: andromeda/nonpublic/galileo/assignment_metadata.proto
def list_trivial_fields_UsagePatternMetadata(ds: DSLSchema):
    """ List all trivial fields of the UsagePatternMetadata type """
    return (
        ds.UsagePatternMetadata.usagePattern,
        ds.UsagePatternMetadata.usageDays,
        ds.UsagePatternMetadata.usagePercentage,
        ds.UsagePatternMetadata.significantGapsCount,
        ds.UsagePatternMetadata.patternReasoning,
        ds.UsagePatternMetadata.lastComputedAt,
    )

# End of file: andromeda/nonpublic/galileo/assignment_metadata.proto

# File: andromeda/nonpublic/webhooks/models/request_analysis_response.proto
def list_trivial_fields_JitRequestAnalysisWebhookResponse(ds: DSLSchema):
    """ List all trivial fields of the JitRequestAnalysisWebhookResponse type """
    return (
        ds.JitRequestAnalysisWebhookResponse.action,
        ds.JitRequestAnalysisWebhookResponse.reason,
        ds.JitRequestAnalysisWebhookResponse.externalReferenceId,
        ds.JitRequestAnalysisWebhookResponse.auditData,
        ds.JitRequestAnalysisWebhookResponse.timestamp,
    )
def list_trivial_user_fields_JitRequestAnalysisWebhookResponse(ds: DSLSchema):
    """ List trivial fields of the JitRequestAnalysisWebhookResponse type accessible to USER role """
    return (
        ds.JitRequestAnalysisWebhookResponse.action,
        ds.JitRequestAnalysisWebhookResponse.reason,
        ds.JitRequestAnalysisWebhookResponse.externalReferenceId,
        ds.JitRequestAnalysisWebhookResponse.auditData,
        ds.JitRequestAnalysisWebhookResponse.timestamp,
    )

# End of file: andromeda/nonpublic/webhooks/models/request_analysis_response.proto

# File: andromeda/api/models/meta.proto
def list_trivial_fields_ProviderEdge(ds: DSLSchema):
    """ List all trivial fields of the ProviderEdge type """
    return (
    )
def list_trivial_fields_ProvidersConnection(ds: DSLSchema):
    """ List all trivial fields of the ProvidersConnection type """
    return (
    )

# End of file: andromeda/api/models/meta.proto

# File: andromeda/api/models/config/tenant_settings.proto
def list_trivial_fields_AccessRequestNotificationSettings(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestNotificationSettings type """
    return (
    )
def list_trivial_fields_SlackChannelNotifications(ds: DSLSchema):
    """ List all trivial fields of the SlackChannelNotifications type """
    return (
        ds.SlackChannelNotifications.enabled,
        ds.SlackChannelNotifications.notificationChannels,
    )
def list_trivial_user_fields_SlackChannelNotifications(ds: DSLSchema):
    """ List trivial fields of the SlackChannelNotifications type accessible to USER role """
    return (
        ds.SlackChannelNotifications.enabled,
        ds.SlackChannelNotifications.notificationChannels,
    )
def list_trivial_fields_TeamsChannelNotifications(ds: DSLSchema):
    """ List all trivial fields of the TeamsChannelNotifications type """
    return (
        ds.TeamsChannelNotifications.enabled,
        ds.TeamsChannelNotifications.notificationChannels,
    )
def list_trivial_user_fields_TeamsChannelNotifications(ds: DSLSchema):
    """ List trivial fields of the TeamsChannelNotifications type accessible to USER role """
    return (
        ds.TeamsChannelNotifications.enabled,
        ds.TeamsChannelNotifications.notificationChannels,
    )
def list_trivial_fields_NotificationSettingSlack(ds: DSLSchema):
    """ List all trivial fields of the NotificationSettingSlack type """
    return (
        ds.NotificationSettingSlack.enabled,
    )
def list_trivial_user_fields_NotificationSettingSlack(ds: DSLSchema):
    """ List trivial fields of the NotificationSettingSlack type accessible to USER role """
    return (
        ds.NotificationSettingSlack.enabled,
    )
def list_trivial_fields_NotificationSettingMicrosoftTeams(ds: DSLSchema):
    """ List all trivial fields of the NotificationSettingMicrosoftTeams type """
    return (
        ds.NotificationSettingMicrosoftTeams.enabled,
        ds.NotificationSettingMicrosoftTeams.microsoftTenantId,
        ds.NotificationSettingMicrosoftTeams.teamsAppCatalogId,
    )
def list_trivial_user_fields_NotificationSettingMicrosoftTeams(ds: DSLSchema):
    """ List trivial fields of the NotificationSettingMicrosoftTeams type accessible to USER role """
    return (
        ds.NotificationSettingMicrosoftTeams.enabled,
        ds.NotificationSettingMicrosoftTeams.microsoftTenantId,
        ds.NotificationSettingMicrosoftTeams.teamsAppCatalogId,
    )
def list_trivial_fields_NotificationSettingEmail(ds: DSLSchema):
    """ List all trivial fields of the NotificationSettingEmail type """
    return (
        ds.NotificationSettingEmail.enabled,
    )

# End of file: andromeda/api/models/config/tenant_settings.proto

# File: andromeda/api/models/config/jit_request.proto
def list_trivial_fields_AccessRequestResourceSetData(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestResourceSetData type """
    return (
        ds.AccessRequestResourceSetData.name,
    )
def list_trivial_user_fields_AccessRequestResourceSetData(ds: DSLSchema):
    """ List trivial fields of the AccessRequestResourceSetData type accessible to USER role """
    return (
        ds.AccessRequestResourceSetData.name,
    )
def list_trivial_fields_AccessRequestResourceRoleData(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestResourceRoleData type """
    return (
        ds.AccessRequestResourceRoleData.serviceType,
        ds.AccessRequestResourceRoleData.allResources,
        ds.AccessRequestResourceRoleData.resourceIds,
        ds.AccessRequestResourceRoleData.externalRoleIds,
        ds.AccessRequestResourceRoleData.roleIds,
    )
def list_trivial_user_fields_AccessRequestResourceRoleData(ds: DSLSchema):
    """ List trivial fields of the AccessRequestResourceRoleData type accessible to USER role """
    return (
        ds.AccessRequestResourceRoleData.serviceType,
        ds.AccessRequestResourceRoleData.allResources,
        ds.AccessRequestResourceRoleData.resourceIds,
        ds.AccessRequestResourceRoleData.externalRoleIds,
        ds.AccessRequestResourceRoleData.roleIds,
    )
def list_trivial_fields_AccessRequestItsmData(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestItsmData type """
    return (
        ds.AccessRequestItsmData.ticketId,
        ds.AccessRequestItsmData.url,
    )
def list_trivial_user_fields_AccessRequestItsmData(ds: DSLSchema):
    """ List trivial fields of the AccessRequestItsmData type accessible to USER role """
    return (
        ds.AccessRequestItsmData.ticketId,
        ds.AccessRequestItsmData.url,
    )
def list_trivial_fields_AccessRequestMetadataKeyNames(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestMetadataKeyNames type """
    return (
        ds.AccessRequestMetadataKeyNames.userName,
        ds.AccessRequestMetadataKeyNames.identityName,
        ds.AccessRequestMetadataKeyNames.policyName,
        ds.AccessRequestMetadataKeyNames.accessGroupName,
        ds.AccessRequestMetadataKeyNames.scopeName,
        ds.AccessRequestMetadataKeyNames.providerName,
    )
def list_trivial_fields_JitPolicyRequestLastRecurrenceDetails(ds: DSLSchema):
    """ List all trivial fields of the JitPolicyRequestLastRecurrenceDetails type """
    return (
        ds.JitPolicyRequestLastRecurrenceDetails.provisionedAt,
        ds.JitPolicyRequestLastRecurrenceDetails.provisioningError,
        ds.JitPolicyRequestLastRecurrenceDetails.deprovisionedAt,
        ds.JitPolicyRequestLastRecurrenceDetails.deprovisioningError,
    )
def list_trivial_user_fields_JitPolicyRequestLastRecurrenceDetails(ds: DSLSchema):
    """ List trivial fields of the JitPolicyRequestLastRecurrenceDetails type accessible to USER role """
    return (
        ds.JitPolicyRequestLastRecurrenceDetails.provisionedAt,
        ds.JitPolicyRequestLastRecurrenceDetails.provisioningError,
        ds.JitPolicyRequestLastRecurrenceDetails.deprovisionedAt,
        ds.JitPolicyRequestLastRecurrenceDetails.deprovisioningError,
    )
def list_trivial_fields_JitPolicyRequestUserAction(ds: DSLSchema):
    """ List all trivial fields of the JitPolicyRequestUserAction type """
    return (
        ds.JitPolicyRequestUserAction.action,
        ds.JitPolicyRequestUserAction.triggeredById,
        ds.JitPolicyRequestUserAction.triggeredByEmail,
        ds.JitPolicyRequestUserAction.triggeredAt,
    )
def list_trivial_user_fields_JitPolicyRequestUserAction(ds: DSLSchema):
    """ List trivial fields of the JitPolicyRequestUserAction type accessible to USER role """
    return (
        ds.JitPolicyRequestUserAction.action,
        ds.JitPolicyRequestUserAction.triggeredAt,
    )
def list_trivial_fields_RequestExtensionUserActionData(ds: DSLSchema):
    """ List all trivial fields of the RequestExtensionUserActionData type """
    return (
        ds.RequestExtensionUserActionData.extendedDuration,
        ds.RequestExtensionUserActionData.comment,
    )
def list_trivial_user_fields_RequestExtensionUserActionData(ds: DSLSchema):
    """ List trivial fields of the RequestExtensionUserActionData type accessible to USER role """
    return (
        ds.RequestExtensionUserActionData.extendedDuration,
    )
def list_trivial_fields_AccessRequestScope(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestScope type """
    return (
        ds.AccessRequestScope.scopeType,
        ds.AccessRequestScope.scopeId,
        ds.AccessRequestScope.scopeName,
    )
def list_trivial_user_fields_AccessRequestScope(ds: DSLSchema):
    """ List trivial fields of the AccessRequestScope type accessible to USER role """
    return (
        ds.AccessRequestScope.scopeType,
        ds.AccessRequestScope.scopeId,
        ds.AccessRequestScope.scopeName,
    )
def list_trivial_fields_NhiLifecycleRequestData(ds: DSLSchema):
    """ List all trivial fields of the NhiLifecycleRequestData type """
    return (
        ds.NhiLifecycleRequestData.serviceIdentityType,
        ds.NhiLifecycleRequestData.displayName,
        ds.NhiLifecycleRequestData.purpose,
        ds.NhiLifecycleRequestData.ownerIdentityIds,
        ds.NhiLifecycleRequestData.requestedKeyType,
    )
def list_trivial_user_fields_NhiLifecycleRequestData(ds: DSLSchema):
    """ List trivial fields of the NhiLifecycleRequestData type accessible to USER role """
    return (
        ds.NhiLifecycleRequestData.serviceIdentityType,
        ds.NhiLifecycleRequestData.displayName,
        ds.NhiLifecycleRequestData.purpose,
        ds.NhiLifecycleRequestData.ownerIdentityIds,
        ds.NhiLifecycleRequestData.requestedKeyType,
    )
def list_trivial_fields_NhiRoleAssignmentRequestData(ds: DSLSchema):
    """ List all trivial fields of the NhiRoleAssignmentRequestData type """
    return (
        ds.NhiRoleAssignmentRequestData.nhiIdentityId,
        ds.NhiRoleAssignmentRequestData.managedNhiId,
        ds.NhiRoleAssignmentRequestData.nhiDisplayName,
        ds.NhiRoleAssignmentRequestData.serviceIdentityType,
    )
def list_trivial_user_fields_NhiRoleAssignmentRequestData(ds: DSLSchema):
    """ List trivial fields of the NhiRoleAssignmentRequestData type accessible to USER role """
    return (
        ds.NhiRoleAssignmentRequestData.nhiIdentityId,
        ds.NhiRoleAssignmentRequestData.managedNhiId,
        ds.NhiRoleAssignmentRequestData.nhiDisplayName,
        ds.NhiRoleAssignmentRequestData.serviceIdentityType,
    )
def list_trivial_fields_NhiLifecycleRoleBindingRequest(ds: DSLSchema):
    """ List all trivial fields of the NhiLifecycleRoleBindingRequest type """
    return (
        ds.NhiLifecycleRoleBindingRequest.roleId,
        ds.NhiLifecycleRoleBindingRequest.scopeId,
        ds.NhiLifecycleRoleBindingRequest.scopeType,
        ds.NhiLifecycleRoleBindingRequest.roleName,
        ds.NhiLifecycleRoleBindingRequest.scopeName,
        ds.NhiLifecycleRoleBindingRequest.roleType,
    )
def list_trivial_user_fields_NhiLifecycleRoleBindingRequest(ds: DSLSchema):
    """ List trivial fields of the NhiLifecycleRoleBindingRequest type accessible to USER role """
    return (
        ds.NhiLifecycleRoleBindingRequest.roleId,
        ds.NhiLifecycleRoleBindingRequest.scopeId,
        ds.NhiLifecycleRoleBindingRequest.scopeType,
        ds.NhiLifecycleRoleBindingRequest.roleName,
        ds.NhiLifecycleRoleBindingRequest.scopeName,
        ds.NhiLifecycleRoleBindingRequest.roleType,
    )

# End of file: andromeda/api/models/config/jit_request.proto

# File: andromeda/api/models/config/tool_application.proto
def list_trivial_fields_ToolParamDescriptor(ds: DSLSchema):
    """ List all trivial fields of the ToolParamDescriptor type """
    return (
        ds.ToolParamDescriptor.name,
        ds.ToolParamDescriptor.path,
        ds.ToolParamDescriptor.type,
        ds.ToolParamDescriptor.itemType,
        ds.ToolParamDescriptor.format,
        ds.ToolParamDescriptor.required,
        ds.ToolParamDescriptor.enumValues,
        ds.ToolParamDescriptor.minimum,
        ds.ToolParamDescriptor.maximum,
        ds.ToolParamDescriptor.pattern,
        ds.ToolParamDescriptor.operators,
    )
def list_trivial_user_fields_ToolParamDescriptor(ds: DSLSchema):
    """ List trivial fields of the ToolParamDescriptor type accessible to USER role """
    return (
        ds.ToolParamDescriptor.name,
        ds.ToolParamDescriptor.path,
        ds.ToolParamDescriptor.type,
        ds.ToolParamDescriptor.itemType,
        ds.ToolParamDescriptor.format,
        ds.ToolParamDescriptor.required,
        ds.ToolParamDescriptor.enumValues,
        ds.ToolParamDescriptor.minimum,
        ds.ToolParamDescriptor.maximum,
        ds.ToolParamDescriptor.pattern,
        ds.ToolParamDescriptor.operators,
    )

# End of file: andromeda/api/models/config/tool_application.proto

# File: andromeda/api/models/config/permission_set_template.proto
def list_trivial_fields_PermissionSetTemplate(ds: DSLSchema):
    """ List all trivial fields of the PermissionSetTemplate type """
    return (
        ds.PermissionSetTemplate.id,
        ds.PermissionSetTemplate.tenantId,
        ds.PermissionSetTemplate.providerId,
        ds.PermissionSetTemplate.name,
        ds.PermissionSetTemplate.description,
        ds.PermissionSetTemplate.scopes,
        ds.PermissionSetTemplate.policyId,
        ds.PermissionSetTemplate.createdBy,
        ds.PermissionSetTemplate.updatedAt,
    )
def list_trivial_user_fields_PermissionSetTemplate(ds: DSLSchema):
    """ List trivial fields of the PermissionSetTemplate type accessible to USER role """
    return (
        ds.PermissionSetTemplate.id,
        ds.PermissionSetTemplate.tenantId,
        ds.PermissionSetTemplate.providerId,
        ds.PermissionSetTemplate.name,
        ds.PermissionSetTemplate.description,
        ds.PermissionSetTemplate.scopes,
        ds.PermissionSetTemplate.policyId,
        ds.PermissionSetTemplate.createdBy,
        ds.PermissionSetTemplate.updatedAt,
    )

# End of file: andromeda/api/models/config/permission_set_template.proto

# File: andromeda/api/models/config/match.proto
def list_trivial_fields_SimpleStringMatchCriteria(ds: DSLSchema):
    """ List all trivial fields of the SimpleStringMatchCriteria type """
    return (
        ds.SimpleStringMatchCriteria.placeholder,
    )
def list_trivial_fields_TagMatch(ds: DSLSchema):
    """ List all trivial fields of the TagMatch type """
    return (
        ds.TagMatch.matchKeyCriteria,
        ds.TagMatch.matchKeyStr,
        ds.TagMatch.matchValueCriteria,
        ds.TagMatch.matchValueStr,
    )
def list_trivial_fields_HrTypeMatch(ds: DSLSchema):
    """ List all trivial fields of the HrTypeMatch type """
    return (
        ds.HrTypeMatch.matchCriteria,
        ds.HrTypeMatch.values,
    )
def list_trivial_fields_ExternalUserStatusMatch(ds: DSLSchema):
    """ List all trivial fields of the ExternalUserStatusMatch type """
    return (
        ds.ExternalUserStatusMatch.matchCriteria,
        ds.ExternalUserStatusMatch.values,
    )
def list_trivial_fields_DepartmentMatch(ds: DSLSchema):
    """ List all trivial fields of the DepartmentMatch type """
    return (
        ds.DepartmentMatch.matchCriteria,
        ds.DepartmentMatch.values,
        ds.DepartmentMatch.applyNotOperation,
    )
def list_trivial_fields_IdentitySignificanceMatch(ds: DSLSchema):
    """ List all trivial fields of the IdentitySignificanceMatch type """
    return (
        ds.IdentitySignificanceMatch.matchCriteria,
        ds.IdentitySignificanceMatch.values,
    )
def list_trivial_fields_TitleMatch(ds: DSLSchema):
    """ List all trivial fields of the TitleMatch type """
    return (
        ds.TitleMatch.values,
        ds.TitleMatch.applyNotOperation,
    )
def list_trivial_fields_CityMatch(ds: DSLSchema):
    """ List all trivial fields of the CityMatch type """
    return (
        ds.CityMatch.matchCriteria,
        ds.CityMatch.values,
        ds.CityMatch.applyNotOperation,
    )
def list_trivial_fields_StateMatch(ds: DSLSchema):
    """ List all trivial fields of the StateMatch type """
    return (
        ds.StateMatch.matchCriteria,
        ds.StateMatch.values,
        ds.StateMatch.applyNotOperation,
    )
def list_trivial_fields_CountryMatch(ds: DSLSchema):
    """ List all trivial fields of the CountryMatch type """
    return (
        ds.CountryMatch.matchCriteria,
        ds.CountryMatch.values,
        ds.CountryMatch.applyNotOperation,
    )
def list_trivial_fields_CompanyMatch(ds: DSLSchema):
    """ List all trivial fields of the CompanyMatch type """
    return (
        ds.CompanyMatch.matchCriteria,
        ds.CompanyMatch.values,
        ds.CompanyMatch.applyNotOperation,
    )
def list_trivial_fields_UserAttributeMatch(ds: DSLSchema):
    """ List all trivial fields of the UserAttributeMatch type """
    return (
        ds.UserAttributeMatch.userAttribute,
        ds.UserAttributeMatch.userAttributeString,
        ds.UserAttributeMatch.matchCriteria,
        ds.UserAttributeMatch.values,
        ds.UserAttributeMatch.applyNotOperation,
    )
def list_trivial_fields_ProviderCategoryMatch(ds: DSLSchema):
    """ List all trivial fields of the ProviderCategoryMatch type """
    return (
        ds.ProviderCategoryMatch.categories,
    )
def list_trivial_fields_ProviderMatch(ds: DSLSchema):
    """ List all trivial fields of the ProviderMatch type """
    return (
        ds.ProviderMatch.matchCriteria,
        ds.ProviderMatch.providerIds,
    )
def list_trivial_fields_GroupMatch(ds: DSLSchema):
    """ List all trivial fields of the GroupMatch type """
    return (
        ds.GroupMatch.matchCriteria,
        ds.GroupMatch.groupIds,
    )
def list_trivial_fields_PrincipalTypeMatch(ds: DSLSchema):
    """ List all trivial fields of the PrincipalTypeMatch type """
    return (
        ds.PrincipalTypeMatch.principalTypes,
    )
def list_trivial_fields_IdentityTypeMatch(ds: DSLSchema):
    """ List all trivial fields of the IdentityTypeMatch type """
    return (
    )
def list_trivial_fields_IdentityTypeSelection(ds: DSLSchema):
    """ List all trivial fields of the IdentityTypeSelection type """
    return (
        ds.IdentityTypeSelection.identityType,
    )
def list_trivial_fields_IdentityMatch(ds: DSLSchema):
    """ List all trivial fields of the IdentityMatch type """
    return (
        ds.IdentityMatch.matchCriteria,
        ds.IdentityMatch.identityIds,
    )
def list_trivial_fields_AssetMatch(ds: DSLSchema):
    """ List all trivial fields of the AssetMatch type """
    return (
        ds.AssetMatch.matchCriteria,
        ds.AssetMatch.assetIds,
        ds.AssetMatch.assetTypes,
        ds.AssetMatch.ownershipStatus,
    )
def list_trivial_fields_ScopeMatch(ds: DSLSchema):
    """ List all trivial fields of the ScopeMatch type """
    return (
        ds.ScopeMatch.matchCriteria,
        ds.ScopeMatch.scopeIds,
    )
def list_trivial_fields_RolesMatch(ds: DSLSchema):
    """ List all trivial fields of the RolesMatch type """
    return (
        ds.RolesMatch.matchCriteria,
        ds.RolesMatch.roleIds,
    )
def list_trivial_fields_ProviderAccountMatch(ds: DSLSchema):
    """ List all trivial fields of the ProviderAccountMatch type """
    return (
        ds.ProviderAccountMatch.matchCriteria,
        ds.ProviderAccountMatch.accountIds,
    )
def list_trivial_fields_ResourceMatch(ds: DSLSchema):
    """ List all trivial fields of the ResourceMatch type """
    return (
        ds.ResourceMatch.matchCriteria,
        ds.ResourceMatch.resourceIds,
    )
def list_trivial_fields_IdentityUsernameMatch(ds: DSLSchema):
    """ List all trivial fields of the IdentityUsernameMatch type """
    return (
        ds.IdentityUsernameMatch.matchCriteria,
        ds.IdentityUsernameMatch.usernames,
    )
def list_trivial_fields_KvTagMatch(ds: DSLSchema):
    """ List all trivial fields of the KvTagMatch type """
    return (
        ds.KvTagMatch.keyMatchCriteria,
        ds.KvTagMatch.key,
        ds.KvTagMatch.valueMatchCriteria,
        ds.KvTagMatch.values,
    )
def list_trivial_fields_UserSignificanceMatch(ds: DSLSchema):
    """ List all trivial fields of the UserSignificanceMatch type """
    return (
        ds.UserSignificanceMatch.matchCriteria,
        ds.UserSignificanceMatch.values,
    )
def list_trivial_fields_UserMatch(ds: DSLSchema):
    """ List all trivial fields of the UserMatch type """
    return (
        ds.UserMatch.matchCriteria,
        ds.UserMatch.userIds,
    )

# End of file: andromeda/api/models/config/match.proto

# File: andromeda/api/models/config/automation_workflow.proto
def list_trivial_fields_AutomationWorkflowType(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowType type """
    return (
        ds.AutomationWorkflowType.kind,
    )
def list_trivial_user_fields_AutomationWorkflowType(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowType type accessible to USER role """
    return (
        ds.AutomationWorkflowType.kind,
    )
def list_trivial_fields_AutomationWorkflowField(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowField type """
    return (
        ds.AutomationWorkflowField.name,
        ds.AutomationWorkflowField.required,
        ds.AutomationWorkflowField.description,
        ds.AutomationWorkflowField.sensitive,
    )
def list_trivial_user_fields_AutomationWorkflowField(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowField type accessible to USER role """
    return (
        ds.AutomationWorkflowField.name,
        ds.AutomationWorkflowField.required,
        ds.AutomationWorkflowField.description,
        ds.AutomationWorkflowField.sensitive,
    )
def list_trivial_fields_AutomationWorkflowInput(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowInput type """
    return (
        ds.AutomationWorkflowInput.name,
        ds.AutomationWorkflowInput.required,
        ds.AutomationWorkflowInput.defaultJson,
        ds.AutomationWorkflowInput.label,
        ds.AutomationWorkflowInput.helpText,
        ds.AutomationWorkflowInput.options,
        ds.AutomationWorkflowInput.sensitive,
    )
def list_trivial_user_fields_AutomationWorkflowInput(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowInput type accessible to USER role """
    return (
        ds.AutomationWorkflowInput.name,
        ds.AutomationWorkflowInput.required,
        ds.AutomationWorkflowInput.defaultJson,
        ds.AutomationWorkflowInput.label,
        ds.AutomationWorkflowInput.helpText,
        ds.AutomationWorkflowInput.options,
        ds.AutomationWorkflowInput.sensitive,
    )
def list_trivial_fields_AutomationWorkflowOutput(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowOutput type """
    return (
        ds.AutomationWorkflowOutput.name,
        ds.AutomationWorkflowOutput.description,
        ds.AutomationWorkflowOutput.sensitive,
    )
def list_trivial_user_fields_AutomationWorkflowOutput(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowOutput type accessible to USER role """
    return (
        ds.AutomationWorkflowOutput.name,
        ds.AutomationWorkflowOutput.description,
        ds.AutomationWorkflowOutput.sensitive,
    )
def list_trivial_fields_AutomationWorkflowValue(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowValue type """
    return (
        ds.AutomationWorkflowValue.literalJson,
        ds.AutomationWorkflowValue.ref,
        ds.AutomationWorkflowValue.template,
        ds.AutomationWorkflowValue.expr,
    )
def list_trivial_user_fields_AutomationWorkflowValue(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowValue type accessible to USER role """
    return (
        ds.AutomationWorkflowValue.literalJson,
        ds.AutomationWorkflowValue.ref,
        ds.AutomationWorkflowValue.template,
        ds.AutomationWorkflowValue.expr,
    )
def list_trivial_fields_AutomationWorkflowDuration(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowDuration type """
    return (
        ds.AutomationWorkflowDuration.value,
        ds.AutomationWorkflowDuration.unit,
    )
def list_trivial_user_fields_AutomationWorkflowDuration(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowDuration type accessible to USER role """
    return (
        ds.AutomationWorkflowDuration.value,
        ds.AutomationWorkflowDuration.unit,
    )
def list_trivial_fields_AutomationWorkflowAction(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowAction type """
    return (
        ds.AutomationWorkflowAction.action,
        ds.AutomationWorkflowAction.onFailure,
    )
def list_trivial_user_fields_AutomationWorkflowAction(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowAction type accessible to USER role """
    return (
        ds.AutomationWorkflowAction.action,
        ds.AutomationWorkflowAction.onFailure,
    )
def list_trivial_fields_AutomationWorkflowActionInput(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowActionInput type """
    return (
        ds.AutomationWorkflowActionInput.name,
    )
def list_trivial_user_fields_AutomationWorkflowActionInput(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowActionInput type accessible to USER role """
    return (
        ds.AutomationWorkflowActionInput.name,
    )
def list_trivial_fields_AutomationWorkflowCondition(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowCondition type """
    return (
        ds.AutomationWorkflowCondition.attribute,
        ds.AutomationWorkflowCondition.operator,
    )
def list_trivial_user_fields_AutomationWorkflowCondition(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowCondition type accessible to USER role """
    return (
        ds.AutomationWorkflowCondition.attribute,
        ds.AutomationWorkflowCondition.operator,
    )
def list_trivial_fields_AutomationWorkflowConditionGroup(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowConditionGroup type """
    return (
        ds.AutomationWorkflowConditionGroup.match,
        ds.AutomationWorkflowConditionGroup.expr,
    )
def list_trivial_user_fields_AutomationWorkflowConditionGroup(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowConditionGroup type accessible to USER role """
    return (
        ds.AutomationWorkflowConditionGroup.match,
        ds.AutomationWorkflowConditionGroup.expr,
    )
def list_trivial_fields_AutomationWorkflowWait(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowWait type """
    return (
        ds.AutomationWorkflowWait.continueOnTimeout,
    )
def list_trivial_user_fields_AutomationWorkflowWait(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowWait type accessible to USER role """
    return (
        ds.AutomationWorkflowWait.continueOnTimeout,
    )
def list_trivial_fields_AutomationWorkflowActionSpec(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowActionSpec type """
    return (
        ds.AutomationWorkflowActionSpec.action,
        ds.AutomationWorkflowActionSpec.version,
        ds.AutomationWorkflowActionSpec.kind,
        ds.AutomationWorkflowActionSpec.displayName,
        ds.AutomationWorkflowActionSpec.description,
        ds.AutomationWorkflowActionSpec.category,
        ds.AutomationWorkflowActionSpec.supportsDryRun,
        ds.AutomationWorkflowActionSpec.isCheck,
        ds.AutomationWorkflowActionSpec.changesResources,
        ds.AutomationWorkflowActionSpec.providerTypes,
        ds.AutomationWorkflowActionSpec.maxAttempts,
        ds.AutomationWorkflowActionSpec.timeoutSeconds,
    )
def list_trivial_user_fields_AutomationWorkflowActionSpec(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowActionSpec type accessible to USER role """
    return (
        ds.AutomationWorkflowActionSpec.action,
        ds.AutomationWorkflowActionSpec.version,
        ds.AutomationWorkflowActionSpec.kind,
        ds.AutomationWorkflowActionSpec.displayName,
        ds.AutomationWorkflowActionSpec.description,
        ds.AutomationWorkflowActionSpec.category,
        ds.AutomationWorkflowActionSpec.supportsDryRun,
        ds.AutomationWorkflowActionSpec.isCheck,
        ds.AutomationWorkflowActionSpec.changesResources,
        ds.AutomationWorkflowActionSpec.providerTypes,
        ds.AutomationWorkflowActionSpec.maxAttempts,
        ds.AutomationWorkflowActionSpec.timeoutSeconds,
    )
def list_trivial_fields_AutomationWorkflowActionErrorSpec(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowActionErrorSpec type """
    return (
        ds.AutomationWorkflowActionErrorSpec.code,
        ds.AutomationWorkflowActionErrorSpec.summary,
        ds.AutomationWorkflowActionErrorSpec.remediation,
        ds.AutomationWorkflowActionErrorSpec.retryable,
    )
def list_trivial_user_fields_AutomationWorkflowActionErrorSpec(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowActionErrorSpec type accessible to USER role """
    return (
        ds.AutomationWorkflowActionErrorSpec.code,
        ds.AutomationWorkflowActionErrorSpec.summary,
        ds.AutomationWorkflowActionErrorSpec.remediation,
        ds.AutomationWorkflowActionErrorSpec.retryable,
    )
def list_trivial_fields_AutomationWorkflowHttpHeader(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowHttpHeader type """
    return (
        ds.AutomationWorkflowHttpHeader.name,
        ds.AutomationWorkflowHttpHeader.value,
    )
def list_trivial_user_fields_AutomationWorkflowHttpHeader(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowHttpHeader type accessible to USER role """
    return (
        ds.AutomationWorkflowHttpHeader.name,
        ds.AutomationWorkflowHttpHeader.value,
    )

# End of file: andromeda/api/models/config/automation_workflow.proto

# File: andromeda/api/models/config/ui_view_options.proto
def list_trivial_fields_UiListViewOptions(ds: DSLSchema):
    """ List all trivial fields of the UiListViewOptions type """
    return (
    )
def list_trivial_fields_UiDefaultSort(ds: DSLSchema):
    """ List all trivial fields of the UiDefaultSort type """
    return (
        ds.UiDefaultSort.column,
        ds.UiDefaultSort.order,
    )
def list_trivial_user_fields_UiDefaultSort(ds: DSLSchema):
    """ List trivial fields of the UiDefaultSort type accessible to USER role """
    return (
        ds.UiDefaultSort.column,
        ds.UiDefaultSort.order,
    )
def list_trivial_fields_UiColumnPreference(ds: DSLSchema):
    """ List all trivial fields of the UiColumnPreference type """
    return (
        ds.UiColumnPreference.column,
        ds.UiColumnPreference.hidden,
    )
def list_trivial_user_fields_UiColumnPreference(ds: DSLSchema):
    """ List trivial fields of the UiColumnPreference type accessible to USER role """
    return (
        ds.UiColumnPreference.column,
        ds.UiColumnPreference.hidden,
    )

# End of file: andromeda/api/models/config/ui_view_options.proto

# File: andromeda/api/models/config/identity.proto
def list_trivial_fields_IdentityConfiguration(ds: DSLSchema):
    """ List all trivial fields of the IdentityConfiguration type """
    return (
        ds.IdentityConfiguration.id,
        ds.IdentityConfiguration.identityId,
        ds.IdentityConfiguration.tenantId,
        ds.IdentityConfiguration.updatedAt,
    )
def list_trivial_fields_IdentityDelegationConfiguration(ds: DSLSchema):
    """ List all trivial fields of the IdentityDelegationConfiguration type """
    return (
        ds.IdentityDelegationConfiguration.delegationStartTime,
        ds.IdentityDelegationConfiguration.delegationEndTime,
        ds.IdentityDelegationConfiguration.delegatedIdentityIds,
    )

# End of file: andromeda/api/models/config/identity.proto

# File: andromeda/api/models/config/jml_policy.proto
def list_trivial_fields_JmlRuleConditions(ds: DSLSchema):
    """ List all trivial fields of the JmlRuleConditions type """
    return (
    )
def list_trivial_fields_JmlRuleConditionGroup(ds: DSLSchema):
    """ List all trivial fields of the JmlRuleConditionGroup type """
    return (
    )
def list_trivial_fields_JmlRuleCondition(ds: DSLSchema):
    """ List all trivial fields of the JmlRuleCondition type """
    return (
    )
def list_trivial_fields_CreateUserActionProfile(ds: DSLSchema):
    """ List all trivial fields of the CreateUserActionProfile type """
    return (
    )
def list_trivial_fields_CreateUserUserNameScheme(ds: DSLSchema):
    """ List all trivial fields of the CreateUserUserNameScheme type """
    return (
        ds.CreateUserUserNameScheme.usernameTemplate,
        ds.CreateUserUserNameScheme.scheme,
    )
def list_trivial_fields_CreateUserActionAttributeMapping(ds: DSLSchema):
    """ List all trivial fields of the CreateUserActionAttributeMapping type """
    return (
        ds.CreateUserActionAttributeMapping.toAttribute,
        ds.CreateUserActionAttributeMapping.toAttributeValue,
        ds.CreateUserActionAttributeMapping.fromAttribute,
        ds.CreateUserActionAttributeMapping.fromAttributeValuePattern,
    )
def list_trivial_fields_UpdateUserActionProfile(ds: DSLSchema):
    """ List all trivial fields of the UpdateUserActionProfile type """
    return (
    )
def list_trivial_fields_ModifyActiveDirectoryParentDnAction(ds: DSLSchema):
    """ List all trivial fields of the ModifyActiveDirectoryParentDnAction type """
    return (
        ds.ModifyActiveDirectoryParentDnAction.parentDn,
    )
def list_trivial_fields_SetActiveDirectoryParentDnAction(ds: DSLSchema):
    """ List all trivial fields of the SetActiveDirectoryParentDnAction type """
    return (
        ds.SetActiveDirectoryParentDnAction.parentDn,
    )
def list_trivial_fields_GrantCrowdstrikeRoleAction(ds: DSLSchema):
    """ List all trivial fields of the GrantCrowdstrikeRoleAction type """
    return (
        ds.GrantCrowdstrikeRoleAction.roleId,
    )
def list_trivial_fields_CreateUserActionNotificationSettings(ds: DSLSchema):
    """ List all trivial fields of the CreateUserActionNotificationSettings type """
    return (
        ds.CreateUserActionNotificationSettings.notificationTemplateId,
    )
def list_trivial_fields_JmlEmailNotificationToAddress(ds: DSLSchema):
    """ List all trivial fields of the JmlEmailNotificationToAddress type """
    return (
        ds.JmlEmailNotificationToAddress.toAddressType,
        ds.JmlEmailNotificationToAddress.customEmailAddress,
    )
def list_trivial_fields_SendNotificationAction(ds: DSLSchema):
    """ List all trivial fields of the SendNotificationAction type """
    return (
        ds.SendNotificationAction.notificationTemplateId,
    )
def list_trivial_fields_CustomWebhookAction(ds: DSLSchema):
    """ List all trivial fields of the CustomWebhookAction type """
    return (
        ds.CustomWebhookAction.webhookId,
        ds.CustomWebhookAction.bodyTemplate,
    )
def list_trivial_fields_JmlPolicySchema(ds: DSLSchema):
    """ List all trivial fields of the JmlPolicySchema type """
    return (
        ds.JmlPolicySchema.resolvedRuleIds,
    )
def list_trivial_fields_JmlPolicyRuleRoute(ds: DSLSchema):
    """ List all trivial fields of the JmlPolicyRuleRoute type """
    return (
        ds.JmlPolicyRuleRoute.source,
    )
def list_trivial_fields_JmlPolicyRuleRouteDestination(ds: DSLSchema):
    """ List all trivial fields of the JmlPolicyRuleRouteDestination type """
    return (
        ds.JmlPolicyRuleRouteDestination.id,
        ds.JmlPolicyRuleRouteDestination.destinationType,
        ds.JmlPolicyRuleRouteDestination.referencedById,
        ds.JmlPolicyRuleRouteDestination.referencedByType,
    )
def list_trivial_fields_JmlActionSchedule(ds: DSLSchema):
    """ List all trivial fields of the JmlActionSchedule type """
    return (
        ds.JmlActionSchedule.anchorKind,
        ds.JmlActionSchedule.dayOffsetMode,
        ds.JmlActionSchedule.dayOffset,
        ds.JmlActionSchedule.timeOfDay,
    )

# End of file: andromeda/api/models/config/jml_policy.proto

# File: andromeda/api/models/config/jit_transaction.proto
def list_trivial_fields_AccessRequestReviewLevelDetails(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestReviewLevelDetails type """
    return (
        ds.AccessRequestReviewLevelDetails.currentReviewLevel,
        ds.AccessRequestReviewLevelDetails.totalReviewLevels,
        ds.AccessRequestReviewLevelDetails.isEscalated,
    )
def list_trivial_user_fields_AccessRequestReviewLevelDetails(ds: DSLSchema):
    """ List trivial fields of the AccessRequestReviewLevelDetails type accessible to USER role """
    return (
        ds.AccessRequestReviewLevelDetails.currentReviewLevel,
    )
def list_trivial_fields_RequiredApprovalsDetails(ds: DSLSchema):
    """ List all trivial fields of the RequiredApprovalsDetails type """
    return (
        ds.RequiredApprovalsDetails.level,
        ds.RequiredApprovalsDetails.minimumRequiredApprovals,
    )
def list_trivial_user_fields_RequiredApprovalsDetails(ds: DSLSchema):
    """ List trivial fields of the RequiredApprovalsDetails type accessible to USER role """
    return (
        ds.RequiredApprovalsDetails.level,
        ds.RequiredApprovalsDetails.minimumRequiredApprovals,
    )
def list_trivial_fields_AccessRequestProvisioningDetails(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestProvisioningDetails type """
    return (
        ds.AccessRequestProvisioningDetails.provisioningPolicy,
        ds.AccessRequestProvisioningDetails.externalBindingId,
        ds.AccessRequestProvisioningDetails.provisionedAt,
        ds.AccessRequestProvisioningDetails.deprovisionedAt,
        ds.AccessRequestProvisioningDetails.deprovisionRetryCount,
        ds.AccessRequestProvisioningDetails.lastDeprovisionRetryAt,
    )
def list_trivial_user_fields_AccessRequestProvisioningDetails(ds: DSLSchema):
    """ List trivial fields of the AccessRequestProvisioningDetails type accessible to USER role """
    return (
        ds.AccessRequestProvisioningDetails.provisioningPolicy,
        ds.AccessRequestProvisioningDetails.externalBindingId,
        ds.AccessRequestProvisioningDetails.provisionedAt,
        ds.AccessRequestProvisioningDetails.deprovisionedAt,
        ds.AccessRequestProvisioningDetails.deprovisionRetryCount,
        ds.AccessRequestProvisioningDetails.lastDeprovisionRetryAt,
    )
def list_trivial_fields_AccessRequestItsmTicket(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestItsmTicket type """
    return (
        ds.AccessRequestItsmTicket.ticketId,
        ds.AccessRequestItsmTicket.url,
        ds.AccessRequestItsmTicket.itsmProfileId,
        ds.AccessRequestItsmTicket.itsmStatus,
        ds.AccessRequestItsmTicket.status,
        ds.AccessRequestItsmTicket.createdAt,
        ds.AccessRequestItsmTicket.resolvedAt,
        ds.AccessRequestItsmTicket.overriddenByUserId,
        ds.AccessRequestItsmTicket.overrideReason,
        ds.AccessRequestItsmTicket.lastCheckedAt,
        ds.AccessRequestItsmTicket.lastError,
        ds.AccessRequestItsmTicket.lastErrorAt,
        ds.AccessRequestItsmTicket.closeRequestedAt,
        ds.AccessRequestItsmTicket.closeReason,
    )
def list_trivial_user_fields_AccessRequestItsmTicket(ds: DSLSchema):
    """ List trivial fields of the AccessRequestItsmTicket type accessible to USER role """
    return (
        ds.AccessRequestItsmTicket.ticketId,
        ds.AccessRequestItsmTicket.url,
        ds.AccessRequestItsmTicket.itsmProfileId,
        ds.AccessRequestItsmTicket.itsmStatus,
        ds.AccessRequestItsmTicket.status,
        ds.AccessRequestItsmTicket.createdAt,
        ds.AccessRequestItsmTicket.resolvedAt,
        ds.AccessRequestItsmTicket.overriddenByUserId,
        ds.AccessRequestItsmTicket.overrideReason,
        ds.AccessRequestItsmTicket.lastCheckedAt,
        ds.AccessRequestItsmTicket.lastError,
        ds.AccessRequestItsmTicket.lastErrorAt,
        ds.AccessRequestItsmTicket.closeRequestedAt,
        ds.AccessRequestItsmTicket.closeReason,
    )
def list_trivial_fields_TicketAccessResult(ds: DSLSchema):
    """ List all trivial fields of the TicketAccessResult type """
    return (
        ds.TicketAccessResult.externalAccessId,
        ds.TicketAccessResult.performedAt,
        ds.TicketAccessResult.outcome,
        ds.TicketAccessResult.error,
        ds.TicketAccessResult.performedBy,
    )
def list_trivial_user_fields_TicketAccessResult(ds: DSLSchema):
    """ List trivial fields of the TicketAccessResult type accessible to USER role """
    return (
        ds.TicketAccessResult.externalAccessId,
        ds.TicketAccessResult.performedAt,
        ds.TicketAccessResult.outcome,
        ds.TicketAccessResult.error,
        ds.TicketAccessResult.performedBy,
    )
def list_trivial_fields_AccessRequestProvisioningCredentials(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestProvisioningCredentials type """
    return (
        ds.AccessRequestProvisioningCredentials.authType,
    )
def list_trivial_user_fields_AccessRequestProvisioningCredentials(ds: DSLSchema):
    """ List trivial fields of the AccessRequestProvisioningCredentials type accessible to USER role """
    return (
        ds.AccessRequestProvisioningCredentials.authType,
    )
def list_trivial_fields_BasicAccessAuthCredentials(ds: DSLSchema):
    """ List all trivial fields of the BasicAccessAuthCredentials type """
    return (
        ds.BasicAccessAuthCredentials.username,
    )
def list_trivial_user_fields_BasicAccessAuthCredentials(ds: DSLSchema):
    """ List trivial fields of the BasicAccessAuthCredentials type accessible to USER role """
    return (
        ds.BasicAccessAuthCredentials.username,
    )
def list_trivial_fields_AccessKeyCredentials(ds: DSLSchema):
    """ List all trivial fields of the AccessKeyCredentials type """
    return (
        ds.AccessKeyCredentials.accessKeyId,
        ds.AccessKeyCredentials.nhiLogin,
        ds.AccessKeyCredentials.secretRef,
    )
def list_trivial_user_fields_AccessKeyCredentials(ds: DSLSchema):
    """ List trivial fields of the AccessKeyCredentials type accessible to USER role """
    return (
        ds.AccessKeyCredentials.accessKeyId,
        ds.AccessKeyCredentials.nhiLogin,
        ds.AccessKeyCredentials.secretRef,
    )
def list_trivial_fields_AccessRequestProvisioningRole(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestProvisioningRole type """
    return (
        ds.AccessRequestProvisioningRole.roleExternalId,
    )
def list_trivial_user_fields_AccessRequestProvisioningRole(ds: DSLSchema):
    """ List trivial fields of the AccessRequestProvisioningRole type accessible to USER role """
    return (
        ds.AccessRequestProvisioningRole.roleExternalId,
    )
def list_trivial_fields_AwsPolicyStatement(ds: DSLSchema):
    """ List all trivial fields of the AwsPolicyStatement type """
    return (
        ds.AwsPolicyStatement.sid,
        ds.AwsPolicyStatement.effect,
        ds.AwsPolicyStatement.actions,
        ds.AwsPolicyStatement.resources,
        ds.AwsPolicyStatement.conditionJson,
    )
def list_trivial_fields_AwsResourcePermissionSetData(ds: DSLSchema):
    """ List all trivial fields of the AwsResourcePermissionSetData type """
    return (
        ds.AwsResourcePermissionSetData.id,
        ds.AwsResourcePermissionSetData.name,
    )
def list_trivial_user_fields_AwsResourcePermissionSetData(ds: DSLSchema):
    """ List trivial fields of the AwsResourcePermissionSetData type accessible to USER role """
    return (
        ds.AwsResourcePermissionSetData.id,
        ds.AwsResourcePermissionSetData.name,
    )
def list_trivial_fields_AgentStepupProvisioningAccessPolicy(ds: DSLSchema):
    """ List all trivial fields of the AgentStepupProvisioningAccessPolicy type """
    return (
        ds.AgentStepupProvisioningAccessPolicy.accessPolicyId,
        ds.AgentStepupProvisioningAccessPolicy.accessPolicyName,
        ds.AgentStepupProvisioningAccessPolicy.toolActions,
    )
def list_trivial_fields_AccessRequestProvisioningGroup(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestProvisioningGroup type """
    return (
        ds.AccessRequestProvisioningGroup.andromedaId,
        ds.AccessRequestProvisioningGroup.externalId,
        ds.AccessRequestProvisioningGroup.externalResourceType,
        ds.AccessRequestProvisioningGroup.name,
    )
def list_trivial_user_fields_AccessRequestProvisioningGroup(ds: DSLSchema):
    """ List trivial fields of the AccessRequestProvisioningGroup type accessible to USER role """
    return (
        ds.AccessRequestProvisioningGroup.name,
    )
def list_trivial_fields_JitPolicyTransactionStatus(ds: DSLSchema):
    """ List all trivial fields of the JitPolicyTransactionStatus type """
    return (
        ds.JitPolicyTransactionStatus.status,
        ds.JitPolicyTransactionStatus.reason,
        ds.JitPolicyTransactionStatus.transitionedAt,
        ds.JitPolicyTransactionStatus.lastStatus,
    )
def list_trivial_user_fields_JitPolicyTransactionStatus(ds: DSLSchema):
    """ List trivial fields of the JitPolicyTransactionStatus type accessible to USER role """
    return (
        ds.JitPolicyTransactionStatus.status,
        ds.JitPolicyTransactionStatus.reason,
        ds.JitPolicyTransactionStatus.transitionedAt,
        ds.JitPolicyTransactionStatus.lastStatus,
    )
def list_trivial_fields_JitPolicyRequestAnalysis(ds: DSLSchema):
    """ List all trivial fields of the JitPolicyRequestAnalysis type """
    return (
        ds.JitPolicyRequestAnalysis.aiReviewRecommendation,
        ds.JitPolicyRequestAnalysis.policyRiskScore,
    )
def list_trivial_user_fields_JitPolicyRequestAnalysis(ds: DSLSchema):
    """ List trivial fields of the JitPolicyRequestAnalysis type accessible to USER role """
    return (
        ds.JitPolicyRequestAnalysis.aiReviewRecommendation,
        ds.JitPolicyRequestAnalysis.policyRiskScore,
    )
def list_trivial_fields_JitPolicyRequestAnalysisCheck(ds: DSLSchema):
    """ List all trivial fields of the JitPolicyRequestAnalysisCheck type """
    return (
        ds.JitPolicyRequestAnalysisCheck.category,
        ds.JitPolicyRequestAnalysisCheck.summary,
        ds.JitPolicyRequestAnalysisCheck.status,
    )
def list_trivial_user_fields_JitPolicyRequestAnalysisCheck(ds: DSLSchema):
    """ List trivial fields of the JitPolicyRequestAnalysisCheck type accessible to USER role """
    return (
        ds.JitPolicyRequestAnalysisCheck.category,
        ds.JitPolicyRequestAnalysisCheck.summary,
        ds.JitPolicyRequestAnalysisCheck.status,
    )
def list_trivial_fields_JitSessionAnalysis(ds: DSLSchema):
    """ List all trivial fields of the JitSessionAnalysis type """
    return (
        ds.JitSessionAnalysis.duration,
        ds.JitSessionAnalysis.summary,
        ds.JitSessionAnalysis.reason,
        ds.JitSessionAnalysis.sessionRecordingFolderLocation,
    )
def list_trivial_user_fields_JitSessionAnalysis(ds: DSLSchema):
    """ List trivial fields of the JitSessionAnalysis type accessible to USER role """
    return (
        ds.JitSessionAnalysis.duration,
        ds.JitSessionAnalysis.summary,
        ds.JitSessionAnalysis.sessionRecordingFolderLocation,
    )

# End of file: andromeda/api/models/config/jit_transaction.proto

# File: andromeda/api/models/config/automation_workflow_execution.proto
def list_trivial_fields_AutomationWorkflowTriggeredBy(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowTriggeredBy type """
    return (
        ds.AutomationWorkflowTriggeredBy.callerType,
        ds.AutomationWorkflowTriggeredBy.callerId,
    )
def list_trivial_user_fields_AutomationWorkflowTriggeredBy(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowTriggeredBy type accessible to USER role """
    return (
        ds.AutomationWorkflowTriggeredBy.callerType,
        ds.AutomationWorkflowTriggeredBy.callerId,
    )
def list_trivial_fields_AutomationWorkflowExecutionError(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowExecutionError type """
    return (
        ds.AutomationWorkflowExecutionError.stepPath,
        ds.AutomationWorkflowExecutionError.attempt,
        ds.AutomationWorkflowExecutionError.code,
        ds.AutomationWorkflowExecutionError.category,
        ds.AutomationWorkflowExecutionError.summary,
        ds.AutomationWorkflowExecutionError.remediation,
        ds.AutomationWorkflowExecutionError.retryable,
        ds.AutomationWorkflowExecutionError.trailStep,
        ds.AutomationWorkflowExecutionError.technicalMessage,
    )
def list_trivial_user_fields_AutomationWorkflowExecutionError(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowExecutionError type accessible to USER role """
    return (
        ds.AutomationWorkflowExecutionError.stepPath,
        ds.AutomationWorkflowExecutionError.attempt,
        ds.AutomationWorkflowExecutionError.code,
        ds.AutomationWorkflowExecutionError.category,
        ds.AutomationWorkflowExecutionError.summary,
        ds.AutomationWorkflowExecutionError.remediation,
        ds.AutomationWorkflowExecutionError.retryable,
        ds.AutomationWorkflowExecutionError.trailStep,
        ds.AutomationWorkflowExecutionError.technicalMessage,
    )
def list_trivial_fields_AutomationWorkflowTrailStep(ds: DSLSchema):
    """ List all trivial fields of the AutomationWorkflowTrailStep type """
    return (
        ds.AutomationWorkflowTrailStep.step,
        ds.AutomationWorkflowTrailStep.status,
        ds.AutomationWorkflowTrailStep.resourceType,
        ds.AutomationWorkflowTrailStep.resourceId,
        ds.AutomationWorkflowTrailStep.occurredAt,
        ds.AutomationWorkflowTrailStep.errorCode,
    )
def list_trivial_user_fields_AutomationWorkflowTrailStep(ds: DSLSchema):
    """ List trivial fields of the AutomationWorkflowTrailStep type accessible to USER role """
    return (
        ds.AutomationWorkflowTrailStep.step,
        ds.AutomationWorkflowTrailStep.status,
        ds.AutomationWorkflowTrailStep.resourceType,
        ds.AutomationWorkflowTrailStep.resourceId,
        ds.AutomationWorkflowTrailStep.occurredAt,
        ds.AutomationWorkflowTrailStep.errorCode,
    )

# End of file: andromeda/api/models/config/automation_workflow_execution.proto

# File: andromeda/api/models/config/schedule.proto
def list_trivial_fields_ReccurenceSettings(ds: DSLSchema):
    """ List all trivial fields of the ReccurenceSettings type """
    return (
        ds.ReccurenceSettings.frequency,
        ds.ReccurenceSettings.interval,
        ds.ReccurenceSettings.until,
        ds.ReccurenceSettings.windowStart,
        ds.ReccurenceSettings.timezone,
    )
def list_trivial_user_fields_ReccurenceSettings(ds: DSLSchema):
    """ List trivial fields of the ReccurenceSettings type accessible to USER role """
    return (
        ds.ReccurenceSettings.frequency,
        ds.ReccurenceSettings.interval,
        ds.ReccurenceSettings.until,
        ds.ReccurenceSettings.windowStart,
    )
def list_trivial_fields_WeekDaysRule(ds: DSLSchema):
    """ List all trivial fields of the WeekDaysRule type """
    return (
        ds.WeekDaysRule.applicableDaysOfWeek,
    )
def list_trivial_user_fields_WeekDaysRule(ds: DSLSchema):
    """ List trivial fields of the WeekDaysRule type accessible to USER role """
    return (
        ds.WeekDaysRule.applicableDaysOfWeek,
    )
def list_trivial_fields_MonthDaysRule(ds: DSLSchema):
    """ List all trivial fields of the MonthDaysRule type """
    return (
        ds.MonthDaysRule.daysOfMonth,
    )

# End of file: andromeda/api/models/config/schedule.proto

# File: andromeda/api/models/config/provider_features.proto
def list_trivial_fields_Options(ds: DSLSchema):
    """ List all trivial fields of the Options type """
    return (
        ds.Options.enabled,
        ds.Options.label,
        ds.Options.option,
    )
def list_trivial_user_fields_Options(ds: DSLSchema):
    """ List trivial fields of the Options type accessible to USER role """
    return (
        ds.Options.enabled,
        ds.Options.label,
        ds.Options.option,
    )
def list_trivial_fields_ProviderRoleActionResourceMapping(ds: DSLSchema):
    """ List all trivial fields of the ProviderRoleActionResourceMapping type """
    return (
        ds.ProviderRoleActionResourceMapping.policyType,
        ds.ProviderRoleActionResourceMapping.roleActionResourceMapping,
        ds.ProviderRoleActionResourceMapping.lateralRoleBindingsSupported,
        ds.ProviderRoleActionResourceMapping.roleInheritanceSupported,
    )
def list_trivial_user_fields_ProviderRoleActionResourceMapping(ds: DSLSchema):
    """ List trivial fields of the ProviderRoleActionResourceMapping type accessible to USER role """
    return (
        ds.ProviderRoleActionResourceMapping.policyType,
        ds.ProviderRoleActionResourceMapping.roleActionResourceMapping,
        ds.ProviderRoleActionResourceMapping.lateralRoleBindingsSupported,
        ds.ProviderRoleActionResourceMapping.roleInheritanceSupported,
    )
def list_trivial_fields_ProviderObjMapping(ds: DSLSchema):
    """ List all trivial fields of the ProviderObjMapping type """
    return (
        ds.ProviderObjMapping.andromedaObjType,
        ds.ProviderObjMapping.supported,
        ds.ProviderObjMapping.label,
        ds.ProviderObjMapping.optional,
    )
def list_trivial_user_fields_ProviderObjMapping(ds: DSLSchema):
    """ List trivial fields of the ProviderObjMapping type accessible to USER role """
    return (
        ds.ProviderObjMapping.andromedaObjType,
        ds.ProviderObjMapping.supported,
        ds.ProviderObjMapping.label,
    )
def list_trivial_fields_ScopeFeatures(ds: DSLSchema):
    """ List all trivial fields of the ScopeFeatures type """
    return (
        ds.ScopeFeatures.scopeType,
        ds.ScopeFeatures.crossScopeAssignmentsSupported,
        ds.ScopeFeatures.riskSupported,
        ds.ScopeFeatures.assignmentsInheritedFromParentScope,
        ds.ScopeFeatures.administrationSupported,
    )
def list_trivial_user_fields_ScopeFeatures(ds: DSLSchema):
    """ List trivial fields of the ScopeFeatures type accessible to USER role """
    return (
        ds.ScopeFeatures.scopeType,
        ds.ScopeFeatures.crossScopeAssignmentsSupported,
        ds.ScopeFeatures.riskSupported,
        ds.ScopeFeatures.assignmentsInheritedFromParentScope,
        ds.ScopeFeatures.administrationSupported,
    )
def list_trivial_fields_ResourceFeatures(ds: DSLSchema):
    """ List all trivial fields of the ResourceFeatures type """
    return (
        ds.ResourceFeatures.isTypeSupported,
        ds.ResourceFeatures.isServiceTypeSupported,
    )
def list_trivial_fields_IdpProviderCapabilities(ds: DSLSchema):
    """ List all trivial fields of the IdpProviderCapabilities type """
    return (
        ds.IdpProviderCapabilities.idpApplicationSupported,
        ds.IdpProviderCapabilities.pushGroupSupported,
    )
def list_trivial_user_fields_IdpProviderCapabilities(ds: DSLSchema):
    """ List trivial fields of the IdpProviderCapabilities type accessible to USER role """
    return (
        ds.IdpProviderCapabilities.idpApplicationSupported,
        ds.IdpProviderCapabilities.pushGroupSupported,
    )
def list_trivial_fields_AccessRequestGroupProvisioningPolicyData(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestGroupProvisioningPolicyData type """
    return (
        ds.AccessRequestGroupProvisioningPolicyData.matchType,
        ds.AccessRequestGroupProvisioningPolicyData.groupCreationSupported,
        ds.AccessRequestGroupProvisioningPolicyData.groupDeletionSupported,
    )
def list_trivial_user_fields_AccessRequestGroupProvisioningPolicyData(ds: DSLSchema):
    """ List trivial fields of the AccessRequestGroupProvisioningPolicyData type accessible to USER role """
    return (
        ds.AccessRequestGroupProvisioningPolicyData.matchType,
        ds.AccessRequestGroupProvisioningPolicyData.groupCreationSupported,
        ds.AccessRequestGroupProvisioningPolicyData.groupDeletionSupported,
    )
def list_trivial_fields_AccessRequestProvisioningPolicySupportData(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestProvisioningPolicySupportData type """
    return (
        ds.AccessRequestProvisioningPolicySupportData.policy,
    )
def list_trivial_user_fields_AccessRequestProvisioningPolicySupportData(ds: DSLSchema):
    """ List trivial fields of the AccessRequestProvisioningPolicySupportData type accessible to USER role """
    return (
        ds.AccessRequestProvisioningPolicySupportData.policy,
    )
def list_trivial_fields_AccessManagementCapabilities(ds: DSLSchema):
    """ List all trivial fields of the AccessManagementCapabilities type """
    return (
        ds.AccessManagementCapabilities.accessManagementSupported,
        ds.AccessManagementCapabilities.accessManagementEnabled,
        ds.AccessManagementCapabilities.suportedEligibilityTypes,
        ds.AccessManagementCapabilities.sessionSummarySupported,
        ds.AccessManagementCapabilities.allowAllResourcesInResourcesetSupported,
        ds.AccessManagementCapabilities.supportedConnectorModes,
    )
def list_trivial_user_fields_AccessManagementCapabilities(ds: DSLSchema):
    """ List trivial fields of the AccessManagementCapabilities type accessible to USER role """
    return (
        ds.AccessManagementCapabilities.accessManagementSupported,
        ds.AccessManagementCapabilities.allowAllResourcesInResourcesetSupported,
        ds.AccessManagementCapabilities.supportedConnectorModes,
    )
def list_trivial_fields_SupportedEligibilityConfigurationByType(ds: DSLSchema):
    """ List all trivial fields of the SupportedEligibilityConfigurationByType type """
    return (
        ds.SupportedEligibilityConfigurationByType.eligibilityType,
    )
def list_trivial_user_fields_SupportedEligibilityConfigurationByType(ds: DSLSchema):
    """ List trivial fields of the SupportedEligibilityConfigurationByType type accessible to USER role """
    return (
        ds.SupportedEligibilityConfigurationByType.eligibilityType,
    )
def list_trivial_fields_SupportedRoleEligibilityConfiguration(ds: DSLSchema):
    """ List all trivial fields of the SupportedRoleEligibilityConfiguration type """
    return (
    )
def list_trivial_fields_SupportedRoleEligibilityScope(ds: DSLSchema):
    """ List all trivial fields of the SupportedRoleEligibilityScope type """
    return (
        ds.SupportedRoleEligibilityScope.scopeType,
    )
def list_trivial_user_fields_SupportedRoleEligibilityScope(ds: DSLSchema):
    """ List trivial fields of the SupportedRoleEligibilityScope type accessible to USER role """
    return (
        ds.SupportedRoleEligibilityScope.scopeType,
    )
def list_trivial_fields_SupportedGroupEligibilityConfiguration(ds: DSLSchema):
    """ List all trivial fields of the SupportedGroupEligibilityConfiguration type """
    return (
    )
def list_trivial_fields_SupportedGroupEligibilityScope(ds: DSLSchema):
    """ List all trivial fields of the SupportedGroupEligibilityScope type """
    return (
        ds.SupportedGroupEligibilityScope.scopeType,
    )
def list_trivial_user_fields_SupportedGroupEligibilityScope(ds: DSLSchema):
    """ List trivial fields of the SupportedGroupEligibilityScope type accessible to USER role """
    return (
        ds.SupportedGroupEligibilityScope.scopeType,
    )
def list_trivial_fields_SupportedResourceSetEligibilityConfiguration(ds: DSLSchema):
    """ List all trivial fields of the SupportedResourceSetEligibilityConfiguration type """
    return (
        ds.SupportedResourceSetEligibilityConfiguration.allowAllResourcesInResourcesetSupported,
        ds.SupportedResourceSetEligibilityConfiguration.andromedaResourcePoliciesSupported,
        ds.SupportedResourceSetEligibilityConfiguration.supportedResourceSetEligibilityConstraints,
    )
def list_trivial_user_fields_SupportedResourceSetEligibilityConfiguration(ds: DSLSchema):
    """ List trivial fields of the SupportedResourceSetEligibilityConfiguration type accessible to USER role """
    return (
        ds.SupportedResourceSetEligibilityConfiguration.allowAllResourcesInResourcesetSupported,
        ds.SupportedResourceSetEligibilityConfiguration.andromedaResourcePoliciesSupported,
        ds.SupportedResourceSetEligibilityConfiguration.supportedResourceSetEligibilityConstraints,
    )
def list_trivial_fields_SupportedResourceSetEligibilityScope(ds: DSLSchema):
    """ List all trivial fields of the SupportedResourceSetEligibilityScope type """
    return (
        ds.SupportedResourceSetEligibilityScope.scopeType,
    )
def list_trivial_user_fields_SupportedResourceSetEligibilityScope(ds: DSLSchema):
    """ List trivial fields of the SupportedResourceSetEligibilityScope type accessible to USER role """
    return (
        ds.SupportedResourceSetEligibilityScope.scopeType,
    )
def list_trivial_fields_SupportedProviderEligibilityConfiguration(ds: DSLSchema):
    """ List all trivial fields of the SupportedProviderEligibilityConfiguration type """
    return (
    )
def list_trivial_fields_SupportedProviderEligibilityScope(ds: DSLSchema):
    """ List all trivial fields of the SupportedProviderEligibilityScope type """
    return (
        ds.SupportedProviderEligibilityScope.scopeType,
    )
def list_trivial_user_fields_SupportedProviderEligibilityScope(ds: DSLSchema):
    """ List trivial fields of the SupportedProviderEligibilityScope type accessible to USER role """
    return (
        ds.SupportedProviderEligibilityScope.scopeType,
    )
def list_trivial_fields_ProviderUarSupportedFeatures(ds: DSLSchema):
    """ List all trivial fields of the ProviderUarSupportedFeatures type """
    return (
    )
def list_trivial_fields_ProviderFeatures(ds: DSLSchema):
    """ List all trivial fields of the ProviderFeatures type """
    return (
        ds.ProviderFeatures.integrationLevel,
        ds.ProviderFeatures.riskSupported,
        ds.ProviderFeatures.userMappingRulesSupported,
        ds.ProviderFeatures.nhiSupported,
        ds.ProviderFeatures.nhiTypes,
        ds.ProviderFeatures.activityLogsSupported,
        ds.ProviderFeatures.accessKeysSupported,
        ds.ProviderFeatures.supportedRecommendationTypes,
        ds.ProviderFeatures.superAdminSupported,
        ds.ProviderFeatures.effectivePermissionSupported,
        ds.ProviderFeatures.adhocProviderInventorySyncDisabled,
        ds.ProviderFeatures.recommendationsDisabled,
        ds.ProviderFeatures.providerLevelRoleBindingsSupported,
        ds.ProviderFeatures.hiToNhiConversionSupported,
        ds.ProviderFeatures.nhiToHiConversionSupported,
        ds.ProviderFeatures.providerActionsSupported,
        ds.ProviderFeatures.passwordRotationConfigSupported,
        ds.ProviderFeatures.scopeTemplateSupported,
        ds.ProviderFeatures.scopeTemplateLabel,
    )
def list_trivial_user_fields_ProviderFeatures(ds: DSLSchema):
    """ List trivial fields of the ProviderFeatures type accessible to USER role """
    return (
        ds.ProviderFeatures.riskSupported,
        ds.ProviderFeatures.activityLogsSupported,
        ds.ProviderFeatures.accessKeysSupported,
        ds.ProviderFeatures.superAdminSupported,
        ds.ProviderFeatures.effectivePermissionSupported,
        ds.ProviderFeatures.adhocProviderInventorySyncDisabled,
        ds.ProviderFeatures.recommendationsDisabled,
        ds.ProviderFeatures.providerLevelRoleBindingsSupported,
        ds.ProviderFeatures.hiToNhiConversionSupported,
        ds.ProviderFeatures.nhiToHiConversionSupported,
        ds.ProviderFeatures.providerActionsSupported,
        ds.ProviderFeatures.passwordRotationConfigSupported,
        ds.ProviderFeatures.scopeTemplateSupported,
        ds.ProviderFeatures.scopeTemplateLabel,
    )
def list_trivial_fields_ObservationCapabilities(ds: DSLSchema):
    """ List all trivial fields of the ObservationCapabilities type """
    return (
        ds.ObservationCapabilities.supportedConnectorModes,
        ds.ObservationCapabilities.baseIam,
        ds.ObservationCapabilities.agentsSupported,
    )
def list_trivial_user_fields_ObservationCapabilities(ds: DSLSchema):
    """ List trivial fields of the ObservationCapabilities type accessible to USER role """
    return (
        ds.ObservationCapabilities.supportedConnectorModes,
        ds.ObservationCapabilities.baseIam,
        ds.ObservationCapabilities.agentsSupported,
    )
def list_trivial_fields_UserLifecycleCapabilities(ds: DSLSchema):
    """ List all trivial fields of the UserLifecycleCapabilities type """
    return (
        ds.UserLifecycleCapabilities.userLifecycleSupported,
        ds.UserLifecycleCapabilities.supportedConnectorModes,
    )
def list_trivial_user_fields_UserLifecycleCapabilities(ds: DSLSchema):
    """ List trivial fields of the UserLifecycleCapabilities type accessible to USER role """
    return (
        ds.UserLifecycleCapabilities.userLifecycleSupported,
        ds.UserLifecycleCapabilities.supportedConnectorModes,
    )
def list_trivial_fields_KeyLifecycleCapabilities(ds: DSLSchema):
    """ List all trivial fields of the KeyLifecycleCapabilities type """
    return (
        ds.KeyLifecycleCapabilities.keyLifecycleSupported,
        ds.KeyLifecycleCapabilities.supportedConnectorModes,
    )
def list_trivial_user_fields_KeyLifecycleCapabilities(ds: DSLSchema):
    """ List trivial fields of the KeyLifecycleCapabilities type accessible to USER role """
    return (
        ds.KeyLifecycleCapabilities.keyLifecycleSupported,
        ds.KeyLifecycleCapabilities.supportedConnectorModes,
    )
def list_trivial_fields_NhiTypeSubTypeInfo(ds: DSLSchema):
    """ List all trivial fields of the NhiTypeSubTypeInfo type """
    return (
        ds.NhiTypeSubTypeInfo.serviceIdentityType,
        ds.NhiTypeSubTypeInfo.subTypeFilterField,
        ds.NhiTypeSubTypeInfo.subTypeValues,
    )
def list_trivial_user_fields_NhiTypeSubTypeInfo(ds: DSLSchema):
    """ List trivial fields of the NhiTypeSubTypeInfo type accessible to USER role """
    return (
        ds.NhiTypeSubTypeInfo.serviceIdentityType,
        ds.NhiTypeSubTypeInfo.subTypeFilterField,
        ds.NhiTypeSubTypeInfo.subTypeValues,
    )
def list_trivial_fields_NativeCustomAppMetadataFieldDependency(ds: DSLSchema):
    """ List all trivial fields of the NativeCustomAppMetadataFieldDependency type """
    return (
        ds.NativeCustomAppMetadataFieldDependency.metadataKey,
        ds.NativeCustomAppMetadataFieldDependency.enabledByMetadataKey,
    )
def list_trivial_user_fields_NativeCustomAppMetadataFieldDependency(ds: DSLSchema):
    """ List trivial fields of the NativeCustomAppMetadataFieldDependency type accessible to USER role """
    return (
        ds.NativeCustomAppMetadataFieldDependency.metadataKey,
        ds.NativeCustomAppMetadataFieldDependency.enabledByMetadataKey,
    )
def list_trivial_fields_NativeCustomAppJsonBlobData(ds: DSLSchema):
    """ List all trivial fields of the NativeCustomAppJsonBlobData type """
    return (
        ds.NativeCustomAppJsonBlobData.metadataHelpText,
        ds.NativeCustomAppJsonBlobData.sampleMetadataJson,
        ds.NativeCustomAppJsonBlobData.credentialsHelpText,
        ds.NativeCustomAppJsonBlobData.sampleCredentialsJson,
        ds.NativeCustomAppJsonBlobData.requiredMetadataKeys,
        ds.NativeCustomAppJsonBlobData.requiredCredentialKeys,
    )
def list_trivial_user_fields_NativeCustomAppJsonBlobData(ds: DSLSchema):
    """ List trivial fields of the NativeCustomAppJsonBlobData type accessible to USER role """
    return (
        ds.NativeCustomAppJsonBlobData.metadataHelpText,
        ds.NativeCustomAppJsonBlobData.sampleMetadataJson,
        ds.NativeCustomAppJsonBlobData.credentialsHelpText,
        ds.NativeCustomAppJsonBlobData.sampleCredentialsJson,
        ds.NativeCustomAppJsonBlobData.requiredMetadataKeys,
        ds.NativeCustomAppJsonBlobData.requiredCredentialKeys,
    )
def list_trivial_fields_NativeCustomAppS3KeyData(ds: DSLSchema):
    """ List all trivial fields of the NativeCustomAppS3KeyData type """
    return (
        ds.NativeCustomAppS3KeyData.metadataHelpText,
        ds.NativeCustomAppS3KeyData.sampleMetadataJson,
        ds.NativeCustomAppS3KeyData.accessKeyIdHelpText,
        ds.NativeCustomAppS3KeyData.secretAccessKeyHelpText,
    )
def list_trivial_user_fields_NativeCustomAppS3KeyData(ds: DSLSchema):
    """ List trivial fields of the NativeCustomAppS3KeyData type accessible to USER role """
    return (
        ds.NativeCustomAppS3KeyData.metadataHelpText,
        ds.NativeCustomAppS3KeyData.sampleMetadataJson,
        ds.NativeCustomAppS3KeyData.accessKeyIdHelpText,
        ds.NativeCustomAppS3KeyData.secretAccessKeyHelpText,
    )
def list_trivial_fields_NativeCustomAppFeatures(ds: DSLSchema):
    """ List all trivial fields of the NativeCustomAppFeatures type """
    return (
        ds.NativeCustomAppFeatures.allowedAuthTypes,
    )
def list_trivial_user_fields_NativeCustomAppFeatures(ds: DSLSchema):
    """ List trivial fields of the NativeCustomAppFeatures type accessible to USER role """
    return (
        ds.NativeCustomAppFeatures.allowedAuthTypes,
    )
def list_trivial_fields_AndromedaInternalProviderCapabilities(ds: DSLSchema):
    """ List all trivial fields of the AndromedaInternalProviderCapabilities type """
    return (
        ds.AndromedaInternalProviderCapabilities.owner,
        ds.AndromedaInternalProviderCapabilities.s3DataBanking,
        ds.AndromedaInternalProviderCapabilities.s3Replay,
        ds.AndromedaInternalProviderCapabilities.providerConfigUi,
        ds.AndromedaInternalProviderCapabilities.testedWithRealCloud,
        ds.AndromedaInternalProviderCapabilities.customerDocumentation,
        ds.AndromedaInternalProviderCapabilities.generalAvailability,
    )
def list_trivial_fields_NhiFeaturesData(ds: DSLSchema):
    """ List all trivial fields of the NhiFeaturesData type """
    return (
        ds.NhiFeaturesData.originScopes,
        ds.NhiFeaturesData.subtypesSupported,
        ds.NhiFeaturesData.nhiLifecycleSupported,
        ds.NhiFeaturesData.supportedConnectorModes,
    )
def list_trivial_user_fields_NhiFeaturesData(ds: DSLSchema):
    """ List trivial fields of the NhiFeaturesData type accessible to USER role """
    return (
        ds.NhiFeaturesData.originScopes,
        ds.NhiFeaturesData.nhiLifecycleSupported,
        ds.NhiFeaturesData.supportedConnectorModes,
    )
def list_trivial_fields_PerAgentNhiOption(ds: DSLSchema):
    """ List all trivial fields of the PerAgentNhiOption type """
    return (
        ds.PerAgentNhiOption.authType,
        ds.PerAgentNhiOption.serviceIdentityType,
        ds.PerAgentNhiOption.keyTypeLabel,
    )
def list_trivial_user_fields_PerAgentNhiOption(ds: DSLSchema):
    """ List trivial fields of the PerAgentNhiOption type accessible to USER role """
    return (
        ds.PerAgentNhiOption.authType,
        ds.PerAgentNhiOption.serviceIdentityType,
        ds.PerAgentNhiOption.keyTypeLabel,
    )
def list_trivial_fields_BrokerFeatures(ds: DSLSchema):
    """ List all trivial fields of the BrokerFeatures type """
    return (
        ds.BrokerFeatures.brokerSupported,
        ds.BrokerFeatures.supportedAndromedaModes,
        ds.BrokerFeatures.requiredAndromedaModes,
    )
def list_trivial_user_fields_BrokerFeatures(ds: DSLSchema):
    """ List trivial fields of the BrokerFeatures type accessible to USER role """
    return (
        ds.BrokerFeatures.brokerSupported,
        ds.BrokerFeatures.supportedAndromedaModes,
        ds.BrokerFeatures.requiredAndromedaModes,
    )
def list_trivial_fields_JmlCapabilities(ds: DSLSchema):
    """ List all trivial fields of the JmlCapabilities type """
    return (
        ds.JmlCapabilities.userOnboardingOffboardingSupported,
        ds.JmlCapabilities.createPasswordSupported,
        ds.JmlCapabilities.requiredUserAttributeFields,
    )
def list_trivial_user_fields_JmlCapabilities(ds: DSLSchema):
    """ List trivial fields of the JmlCapabilities type accessible to USER role """
    return (
        ds.JmlCapabilities.userOnboardingOffboardingSupported,
        ds.JmlCapabilities.createPasswordSupported,
        ds.JmlCapabilities.requiredUserAttributeFields,
    )

# End of file: andromeda/api/models/config/provider_features.proto

# File: andromeda/api/models/config/policy_eligibility_mapping.proto
def list_trivial_fields_ManagedEligibilityDetails(ds: DSLSchema):
    """ List all trivial fields of the ManagedEligibilityDetails type """
    return (
        ds.ManagedEligibilityDetails.isManaged,
        ds.ManagedEligibilityDetails.managedBy,
        ds.ManagedEligibilityDetails.managedExternalId,
    )
def list_trivial_fields_ProvisioningGroupConfiguration(ds: DSLSchema):
    """ List all trivial fields of the ProvisioningGroupConfiguration type """
    return (
        ds.ProvisioningGroupConfiguration.name,
        ds.ProvisioningGroupConfiguration.id,
    )
def list_trivial_fields_PolicyProvisioningConditionsData(ds: DSLSchema):
    """ List all trivial fields of the PolicyProvisioningConditionsData type """
    return (
    )
def list_trivial_fields_AzureConditions(ds: DSLSchema):
    """ List all trivial fields of the AzureConditions type """
    return (
        ds.AzureConditions.resolvedRawCode,
        ds.AzureConditions.rawCode,
    )
def list_trivial_user_fields_AzureConditions(ds: DSLSchema):
    """ List trivial fields of the AzureConditions type accessible to USER role """
    return (
        ds.AzureConditions.resolvedRawCode,
    )
def list_trivial_fields_AzureRoleAssignmentConditionsRules(ds: DSLSchema):
    """ List all trivial fields of the AzureRoleAssignmentConditionsRules type """
    return (
    )
def list_trivial_fields_AzureRoleAssignmentCondition(ds: DSLSchema):
    """ List all trivial fields of the AzureRoleAssignmentCondition type """
    return (
    )
def list_trivial_fields_AzureRoleAssignmentMatchTarget(ds: DSLSchema):
    """ List all trivial fields of the AzureRoleAssignmentMatchTarget type """
    return (
    )
def list_trivial_fields_AzureResourceMatch(ds: DSLSchema):
    """ List all trivial fields of the AzureResourceMatch type """
    return (
    )
def list_trivial_fields_EligibilityConstraint(ds: DSLSchema):
    """ List all trivial fields of the EligibilityConstraint type """
    return (
        ds.EligibilityConstraint.scopeType,
    )
def list_trivial_fields_ScopeTagConstraint(ds: DSLSchema):
    """ List all trivial fields of the ScopeTagConstraint type """
    return (
    )
def list_trivial_fields_EligibilityConstraintTagMatch(ds: DSLSchema):
    """ List all trivial fields of the EligibilityConstraintTagMatch type """
    return (
        ds.EligibilityConstraintTagMatch.tagKey,
        ds.EligibilityConstraintTagMatch.matchCriteria,
        ds.EligibilityConstraintTagMatch.tagValue,
    )
def list_trivial_fields_ResourceGroupIdConstraints(ds: DSLSchema):
    """ List all trivial fields of the ResourceGroupIdConstraints type """
    return (
        ds.ResourceGroupIdConstraints.resourceGroupIds,
    )
def list_trivial_fields_PolicyEligibilityProfileSelectionConditions(ds: DSLSchema):
    """ List all trivial fields of the PolicyEligibilityProfileSelectionConditions type """
    return (
    )
def list_trivial_fields_PolicyEligibilityProfileSelectionCondition(ds: DSLSchema):
    """ List all trivial fields of the PolicyEligibilityProfileSelectionCondition type """
    return (
        ds.PolicyEligibilityProfileSelectionCondition.conditionType,
    )
def list_trivial_fields_RequestDateProfileCondition(ds: DSLSchema):
    """ List all trivial fields of the RequestDateProfileCondition type """
    return (
        ds.RequestDateProfileCondition.criteria,
        ds.RequestDateProfileCondition.targetAttribute,
        ds.RequestDateProfileCondition.accessRequestProfileId,
    )

# End of file: andromeda/api/models/config/policy_eligibility_mapping.proto

# File: andromeda/api/models/config/jit_profile.proto
def list_trivial_fields_AccessRequestProfileRevokeDiscoveredAssignmentConfig(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestProfileRevokeDiscoveredAssignmentConfig type """
    return (
        ds.AccessRequestProfileRevokeDiscoveredAssignmentConfig.enabled,
        ds.AccessRequestProfileRevokeDiscoveredAssignmentConfig.assignmentViaGroupAccessRevocationEnabled,
        ds.AccessRequestProfileRevokeDiscoveredAssignmentConfig.crossScopedAssignmentRevocationEnabled,
    )
def list_trivial_user_fields_AccessRequestProfileRevokeDiscoveredAssignmentConfig(ds: DSLSchema):
    """ List trivial fields of the AccessRequestProfileRevokeDiscoveredAssignmentConfig type accessible to USER role """
    return (
        ds.AccessRequestProfileRevokeDiscoveredAssignmentConfig.enabled,
    )
def list_trivial_fields_AccessRequestOncallSettings(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestOncallSettings type """
    return (
        ds.AccessRequestOncallSettings.accessRequesterOncallCheckEnabled,
    )
def list_trivial_user_fields_AccessRequestOncallSettings(ds: DSLSchema):
    """ List trivial fields of the AccessRequestOncallSettings type accessible to USER role """
    return (
        ds.AccessRequestOncallSettings.accessRequesterOncallCheckEnabled,
    )
def list_trivial_fields_AccessRequestItsmSettings(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestItsmSettings type """
    return (
        ds.AccessRequestItsmSettings.validItsmTicketCheckEnabled,
        ds.AccessRequestItsmSettings.accessRequesterItsmTicketCheckEnabled,
        ds.AccessRequestItsmSettings.itsmResolutionStatusBasedDeprovisioningEnabled,
        ds.AccessRequestItsmSettings.validItsmTicketStatusCheckEnabled,
        ds.AccessRequestItsmSettings.accessRequesterIsReporterCheckEnabled,
        ds.AccessRequestItsmSettings.accessRequesterIsAssigneeCheckEnabled,
    )
def list_trivial_user_fields_AccessRequestItsmSettings(ds: DSLSchema):
    """ List trivial fields of the AccessRequestItsmSettings type accessible to USER role """
    return (
        ds.AccessRequestItsmSettings.validItsmTicketCheckEnabled,
        ds.AccessRequestItsmSettings.accessRequesterItsmTicketCheckEnabled,
        ds.AccessRequestItsmSettings.itsmResolutionStatusBasedDeprovisioningEnabled,
        ds.AccessRequestItsmSettings.validItsmTicketStatusCheckEnabled,
        ds.AccessRequestItsmSettings.accessRequesterIsReporterCheckEnabled,
        ds.AccessRequestItsmSettings.accessRequesterIsAssigneeCheckEnabled,
    )
def list_trivial_fields_AccessRequestExtensionConfig(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestExtensionConfig type """
    return (
        ds.AccessRequestExtensionConfig.maxExtensionRequestCount,
        ds.AccessRequestExtensionConfig.maxExtensionDuration,
        ds.AccessRequestExtensionConfig.enabled,
        ds.AccessRequestExtensionConfig.defaultExtensionDuration,
    )
def list_trivial_user_fields_AccessRequestExtensionConfig(ds: DSLSchema):
    """ List trivial fields of the AccessRequestExtensionConfig type accessible to USER role """
    return (
        ds.AccessRequestExtensionConfig.maxExtensionRequestCount,
        ds.AccessRequestExtensionConfig.maxExtensionDuration,
        ds.AccessRequestExtensionConfig.enabled,
        ds.AccessRequestExtensionConfig.defaultExtensionDuration,
    )
def list_trivial_fields_AccessRequestValidationConfig(ds: DSLSchema):
    """ List all trivial fields of the AccessRequestValidationConfig type """
    return (
        ds.AccessRequestValidationConfig.minDuration,
        ds.AccessRequestValidationConfig.maxDuration,
        ds.AccessRequestValidationConfig.allowedRequestTypes,
        ds.AccessRequestValidationConfig.maxScheduledRequestsCount,
        ds.AccessRequestValidationConfig.recurringJitEnabled,
        ds.AccessRequestValidationConfig.eligibilityBasedRevocationStrategy,
        ds.AccessRequestValidationConfig.requestExpirationDays,
        ds.AccessRequestValidationConfig.revokeOngoingAccessOnExternalRiskSignal,
    )
def list_trivial_user_fields_AccessRequestValidationConfig(ds: DSLSchema):
    """ List trivial fields of the AccessRequestValidationConfig type accessible to USER role """
    return (
        ds.AccessRequestValidationConfig.minDuration,
        ds.AccessRequestValidationConfig.maxDuration,
        ds.AccessRequestValidationConfig.allowedRequestTypes,
        ds.AccessRequestValidationConfig.recurringJitEnabled,
    )
def list_trivial_fields_AgentStepUpGrantConfig(ds: DSLSchema):
    """ List all trivial fields of the AgentStepUpGrantConfig type """
    return (
        ds.AgentStepUpGrantConfig.grantSeconds,
        ds.AgentStepUpGrantConfig.bindToArguments,
    )
def list_trivial_user_fields_AgentStepUpGrantConfig(ds: DSLSchema):
    """ List trivial fields of the AgentStepUpGrantConfig type accessible to USER role """
    return (
        ds.AgentStepUpGrantConfig.grantSeconds,
        ds.AgentStepUpGrantConfig.bindToArguments,
    )

# End of file: andromeda/api/models/config/jit_profile.proto

# File: andromeda/api/models/config/accepted_significance.proto
def list_trivial_fields_AcceptedSignificance(ds: DSLSchema):
    """ List all trivial fields of the AcceptedSignificance type """
    return (
        ds.AcceptedSignificance.id,
        ds.AcceptedSignificance.principalId,
        ds.AcceptedSignificance.principalType,
        ds.AcceptedSignificance.tenantId,
        ds.AcceptedSignificance.scopeId,
        ds.AcceptedSignificance.scopeType,
        ds.AcceptedSignificance.significances,
        ds.AcceptedSignificance.updatedAt,
    )

# End of file: andromeda/api/models/config/accepted_significance.proto

# File: andromeda/api/models/config/notification_template.proto
def list_trivial_fields_NotificationTemplate(ds: DSLSchema):
    """ List all trivial fields of the NotificationTemplate type """
    return (
        ds.NotificationTemplate.id,
        ds.NotificationTemplate.tenantId,
        ds.NotificationTemplate.name,
        ds.NotificationTemplate.description,
        ds.NotificationTemplate.subject,
        ds.NotificationTemplate.htmlContent,
        ds.NotificationTemplate.moduleType,
        ds.NotificationTemplate.templateType,
        ds.NotificationTemplate.templateOriginType,
        ds.NotificationTemplate.updatedAt,
    )

# End of file: andromeda/api/models/config/notification_template.proto

# File: andromeda/api/models/config/jit_review.proto
def list_trivial_fields_ReviewDelegationDetails(ds: DSLSchema):
    """ List all trivial fields of the ReviewDelegationDetails type """
    return (
        ds.ReviewDelegationDetails.originalReviewerIdentityId,
        ds.ReviewDelegationDetails.originalReviewId,
    )

# End of file: andromeda/api/models/config/jit_review.proto

# File: andromeda/api/models/config/campaign_template.proto
def list_trivial_fields_CampaignAccessRevocationPolicy(ds: DSLSchema):
    """ List all trivial fields of the CampaignAccessRevocationPolicy type """
    return (
        ds.CampaignAccessRevocationPolicy.accessRevocationCheckEnabled,
        ds.CampaignAccessRevocationPolicy.automatedAccessRevocationEnabled,
        ds.CampaignAccessRevocationPolicy.groupMembershipRevocationEnabled,
    )
def list_trivial_user_fields_CampaignAccessRevocationPolicy(ds: DSLSchema):
    """ List trivial fields of the CampaignAccessRevocationPolicy type accessible to USER role """
    return (
        ds.CampaignAccessRevocationPolicy.accessRevocationCheckEnabled,
        ds.CampaignAccessRevocationPolicy.automatedAccessRevocationEnabled,
    )
def list_trivial_fields_CampaignOwnersTemplate(ds: DSLSchema):
    """ List all trivial fields of the CampaignOwnersTemplate type """
    return (
    )
def list_trivial_fields_IdentityPersonaCampaignOwnersTemplate(ds: DSLSchema):
    """ List all trivial fields of the IdentityPersonaCampaignOwnersTemplate type """
    return (
        ds.IdentityPersonaCampaignOwnersTemplate.identityIds,
    )
def list_trivial_fields_AccessReviewerIdentityTemplate(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewerIdentityTemplate type """
    return (
        ds.AccessReviewerIdentityTemplate.identityId,
        ds.AccessReviewerIdentityTemplate.identityIds,
    )
def list_trivial_fields_CampaignReviewerAssignmentScheme(ds: DSLSchema):
    """ List all trivial fields of the CampaignReviewerAssignmentScheme type """
    return (
        ds.CampaignReviewerAssignmentScheme.personaType,
        ds.CampaignReviewerAssignmentScheme.fallbackReviewerId,
    )
def list_trivial_fields_CampaignReviewerAssignmentTemplate(ds: DSLSchema):
    """ List all trivial fields of the CampaignReviewerAssignmentTemplate type """
    return (
        ds.CampaignReviewerAssignmentTemplate.personaType,
    )
def list_trivial_fields_ProviderTypeMatch(ds: DSLSchema):
    """ List all trivial fields of the ProviderTypeMatch type """
    return (
        ds.ProviderTypeMatch.providerTypes,
    )
def list_trivial_fields_AccessReviewRuleCondition(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewRuleCondition type """
    return (
    )
def list_trivial_fields_AccessReviewRoleBlastRiskCheck(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewRoleBlastRiskCheck type """
    return (
        ds.AccessReviewRoleBlastRiskCheck.matchCriteria,
        ds.AccessReviewRoleBlastRiskCheck.blastRiskThreshold,
    )
def list_trivial_fields_AccessReviewRecentlyApprovedCheck(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewRecentlyApprovedCheck type """
    return (
        ds.AccessReviewRecentlyApprovedCheck.lastApprovalThresholdSeconds,
    )
def list_trivial_fields_AccessReviewIdentityStatusCheck(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewIdentityStatusCheck type """
    return (
        ds.AccessReviewIdentityStatusCheck.matchCriteria,
        ds.AccessReviewIdentityStatusCheck.identityStatus,
    )
def list_trivial_fields_AccessReviewPolicyLastUsageCheck(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewPolicyLastUsageCheck type """
    return (
        ds.AccessReviewPolicyLastUsageCheck.policyLastUsageThresholdSecs,
    )
def list_trivial_fields_AccessReviewLastIdentityActivityCheck(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewLastIdentityActivityCheck type """
    return (
        ds.AccessReviewLastIdentityActivityCheck.lastIdentityActivityThresholdSecs,
    )
def list_trivial_fields_AccessReviewAnalysisCheck(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewAnalysisCheck type """
    return (
        ds.AccessReviewAnalysisCheck.enabled,
        ds.AccessReviewAnalysisCheck.name,
        ds.AccessReviewAnalysisCheck.action,
        ds.AccessReviewAnalysisCheck.checkType,
    )
def list_trivial_fields_AccessReviewAnalysisPolicy(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewAnalysisPolicy type """
    return (
    )
def list_trivial_fields_CampaignNotificationsConfig(ds: DSLSchema):
    """ List all trivial fields of the CampaignNotificationsConfig type """
    return (
        ds.CampaignNotificationsConfig.reviewReminderIntervalDays,
        ds.CampaignNotificationsConfig.dailyReminderThresholdDays,
        ds.CampaignNotificationsConfig.digestRecipients,
        ds.CampaignNotificationsConfig.notifyDigestOnCampaignCompletion,
        ds.CampaignNotificationsConfig.signoffReportType,
    )
def list_trivial_user_fields_CampaignNotificationsConfig(ds: DSLSchema):
    """ List trivial fields of the CampaignNotificationsConfig type accessible to USER role """
    return (
        ds.CampaignNotificationsConfig.notifyDigestOnCampaignCompletion,
    )
def list_trivial_fields_EligibilityStatusMatch(ds: DSLSchema):
    """ List all trivial fields of the EligibilityStatusMatch type """
    return (
        ds.EligibilityStatusMatch.matchCriteria,
        ds.EligibilityStatusMatch.values,
    )
def list_trivial_fields_CampaignScheduleConfig(ds: DSLSchema):
    """ List all trivial fields of the CampaignScheduleConfig type """
    return (
        ds.CampaignScheduleConfig.startDate,
        ds.CampaignScheduleConfig.autoActivateCampaign,
        ds.CampaignScheduleConfig.campaignDuration,
        ds.CampaignScheduleConfig.timezone,
    )
def list_trivial_fields_CampaignTemplateProviderCategoryFilter(ds: DSLSchema):
    """ List all trivial fields of the CampaignTemplateProviderCategoryFilter type """
    return (
        ds.CampaignTemplateProviderCategoryFilter.mode,
        ds.CampaignTemplateProviderCategoryFilter.categories,
    )
def list_trivial_user_fields_CampaignTemplateProviderCategoryFilter(ds: DSLSchema):
    """ List trivial fields of the CampaignTemplateProviderCategoryFilter type accessible to USER role """
    return (
        ds.CampaignTemplateProviderCategoryFilter.mode,
        ds.CampaignTemplateProviderCategoryFilter.categories,
    )
def list_trivial_fields_CampaignTemplateProviderScopeOption(ds: DSLSchema):
    """ List all trivial fields of the CampaignTemplateProviderScopeOption type """
    return (
        ds.CampaignTemplateProviderScopeOption.supported,
    )
def list_trivial_user_fields_CampaignTemplateProviderScopeOption(ds: DSLSchema):
    """ List trivial fields of the CampaignTemplateProviderScopeOption type accessible to USER role """
    return (
        ds.CampaignTemplateProviderScopeOption.supported,
    )
def list_trivial_fields_CampaignTemplateAccountScopeOption(ds: DSLSchema):
    """ List all trivial fields of the CampaignTemplateAccountScopeOption type """
    return (
        ds.CampaignTemplateAccountScopeOption.supported,
    )
def list_trivial_user_fields_CampaignTemplateAccountScopeOption(ds: DSLSchema):
    """ List trivial fields of the CampaignTemplateAccountScopeOption type accessible to USER role """
    return (
        ds.CampaignTemplateAccountScopeOption.supported,
    )
def list_trivial_fields_CampaignTemplateRoleScopeOption(ds: DSLSchema):
    """ List all trivial fields of the CampaignTemplateRoleScopeOption type """
    return (
        ds.CampaignTemplateRoleScopeOption.supported,
    )
def list_trivial_user_fields_CampaignTemplateRoleScopeOption(ds: DSLSchema):
    """ List trivial fields of the CampaignTemplateRoleScopeOption type accessible to USER role """
    return (
        ds.CampaignTemplateRoleScopeOption.supported,
    )
def list_trivial_fields_CampaignTemplateGroupsScopeOption(ds: DSLSchema):
    """ List all trivial fields of the CampaignTemplateGroupsScopeOption type """
    return (
        ds.CampaignTemplateGroupsScopeOption.supported,
        ds.CampaignTemplateGroupsScopeOption.list,
        ds.CampaignTemplateGroupsScopeOption.tag,
    )
def list_trivial_user_fields_CampaignTemplateGroupsScopeOption(ds: DSLSchema):
    """ List trivial fields of the CampaignTemplateGroupsScopeOption type accessible to USER role """
    return (
        ds.CampaignTemplateGroupsScopeOption.supported,
        ds.CampaignTemplateGroupsScopeOption.list,
        ds.CampaignTemplateGroupsScopeOption.tag,
    )
def list_trivial_fields_CampaignTemplateResourceScopeOption(ds: DSLSchema):
    """ List all trivial fields of the CampaignTemplateResourceScopeOption type """
    return (
        ds.CampaignTemplateResourceScopeOption.supported,
        ds.CampaignTemplateResourceScopeOption.list,
        ds.CampaignTemplateResourceScopeOption.tag,
    )
def list_trivial_user_fields_CampaignTemplateResourceScopeOption(ds: DSLSchema):
    """ List trivial fields of the CampaignTemplateResourceScopeOption type accessible to USER role """
    return (
        ds.CampaignTemplateResourceScopeOption.supported,
        ds.CampaignTemplateResourceScopeOption.list,
        ds.CampaignTemplateResourceScopeOption.tag,
    )
def list_trivial_fields_CampaignTemplateScopeOptions(ds: DSLSchema):
    """ List all trivial fields of the CampaignTemplateScopeOptions type """
    return (
    )
def list_trivial_fields_CampaignOptionKnobs(ds: DSLSchema):
    """ List all trivial fields of the CampaignOptionKnobs type """
    return (
        ds.CampaignOptionKnobs.entitlementType,
    )
def list_trivial_user_fields_CampaignOptionKnobs(ds: DSLSchema):
    """ List trivial fields of the CampaignOptionKnobs type accessible to USER role """
    return (
        ds.CampaignOptionKnobs.entitlementType,
    )
def list_trivial_fields_CampaignTemplateFilterOption(ds: DSLSchema):
    """ List all trivial fields of the CampaignTemplateFilterOption type """
    return (
        ds.CampaignTemplateFilterOption.supported,
        ds.CampaignTemplateFilterOption.supportedValues,
    )
def list_trivial_user_fields_CampaignTemplateFilterOption(ds: DSLSchema):
    """ List trivial fields of the CampaignTemplateFilterOption type accessible to USER role """
    return (
        ds.CampaignTemplateFilterOption.supported,
        ds.CampaignTemplateFilterOption.supportedValues,
    )
def list_trivial_fields_CampaignTemplateUserFilterOption(ds: DSLSchema):
    """ List all trivial fields of the CampaignTemplateUserFilterOption type """
    return (
        ds.CampaignTemplateUserFilterOption.supported,
        ds.CampaignTemplateUserFilterOption.userMatch,
        ds.CampaignTemplateUserFilterOption.userSignificance,
        ds.CampaignTemplateUserFilterOption.userSupportedValues,
    )
def list_trivial_user_fields_CampaignTemplateUserFilterOption(ds: DSLSchema):
    """ List trivial fields of the CampaignTemplateUserFilterOption type accessible to USER role """
    return (
        ds.CampaignTemplateUserFilterOption.supported,
        ds.CampaignTemplateUserFilterOption.userMatch,
        ds.CampaignTemplateUserFilterOption.userSignificance,
        ds.CampaignTemplateUserFilterOption.userSupportedValues,
    )
def list_trivial_fields_CampaignTemplatePrincipalTypeFilterOption(ds: DSLSchema):
    """ List all trivial fields of the CampaignTemplatePrincipalTypeFilterOption type """
    return (
        ds.CampaignTemplatePrincipalTypeFilterOption.supported,
        ds.CampaignTemplatePrincipalTypeFilterOption.supportedValues,
    )
def list_trivial_user_fields_CampaignTemplatePrincipalTypeFilterOption(ds: DSLSchema):
    """ List trivial fields of the CampaignTemplatePrincipalTypeFilterOption type accessible to USER role """
    return (
        ds.CampaignTemplatePrincipalTypeFilterOption.supported,
        ds.CampaignTemplatePrincipalTypeFilterOption.supportedValues,
    )
def list_trivial_fields_CampaignTemplateFiltersOptions(ds: DSLSchema):
    """ List all trivial fields of the CampaignTemplateFiltersOptions type """
    return (
    )
def list_trivial_fields_CampaignReviewerPersonaScopeOwnerOptions(ds: DSLSchema):
    """ List all trivial fields of the CampaignReviewerPersonaScopeOwnerOptions type """
    return (
        ds.CampaignReviewerPersonaScopeOwnerOptions.providerOwnerOption,
        ds.CampaignReviewerPersonaScopeOwnerOptions.accountOwnerOption,
        ds.CampaignReviewerPersonaScopeOwnerOptions.roleOwnerOption,
    )
def list_trivial_user_fields_CampaignReviewerPersonaScopeOwnerOptions(ds: DSLSchema):
    """ List trivial fields of the CampaignReviewerPersonaScopeOwnerOptions type accessible to USER role """
    return (
        ds.CampaignReviewerPersonaScopeOwnerOptions.providerOwnerOption,
        ds.CampaignReviewerPersonaScopeOwnerOptions.accountOwnerOption,
        ds.CampaignReviewerPersonaScopeOwnerOptions.roleOwnerOption,
    )
def list_trivial_fields_CampaignTemplateAllowedReviewerPersonaOption(ds: DSLSchema):
    """ List all trivial fields of the CampaignTemplateAllowedReviewerPersonaOption type """
    return (
        ds.CampaignTemplateAllowedReviewerPersonaOption.persona,
    )
def list_trivial_user_fields_CampaignTemplateAllowedReviewerPersonaOption(ds: DSLSchema):
    """ List trivial fields of the CampaignTemplateAllowedReviewerPersonaOption type accessible to USER role """
    return (
        ds.CampaignTemplateAllowedReviewerPersonaOption.persona,
    )
def list_trivial_fields_CampaignTemplateReviewersConfigurationOptions(ds: DSLSchema):
    """ List all trivial fields of the CampaignTemplateReviewersConfigurationOptions type """
    return (
    )
def list_trivial_fields_CampaignTemplateReviewersConfigurationOptionKnob(ds: DSLSchema):
    """ List all trivial fields of the CampaignTemplateReviewersConfigurationOptionKnob type """
    return (
        ds.CampaignTemplateReviewersConfigurationOptionKnob.supported,
        ds.CampaignTemplateReviewersConfigurationOptionKnob.defaultValue,
    )
def list_trivial_user_fields_CampaignTemplateReviewersConfigurationOptionKnob(ds: DSLSchema):
    """ List trivial fields of the CampaignTemplateReviewersConfigurationOptionKnob type accessible to USER role """
    return (
        ds.CampaignTemplateReviewersConfigurationOptionKnob.supported,
        ds.CampaignTemplateReviewersConfigurationOptionKnob.defaultValue,
    )
def list_trivial_fields_CampaignTemplateReviewerColumnOption(ds: DSLSchema):
    """ List all trivial fields of the CampaignTemplateReviewerColumnOption type """
    return (
        ds.CampaignTemplateReviewerColumnOption.column,
        ds.CampaignTemplateReviewerColumnOption.sortable,
        ds.CampaignTemplateReviewerColumnOption.filterable,
        ds.CampaignTemplateReviewerColumnOption.mandatory,
        ds.CampaignTemplateReviewerColumnOption.hiddenByDefault,
    )
def list_trivial_user_fields_CampaignTemplateReviewerColumnOption(ds: DSLSchema):
    """ List trivial fields of the CampaignTemplateReviewerColumnOption type accessible to USER role """
    return (
        ds.CampaignTemplateReviewerColumnOption.column,
        ds.CampaignTemplateReviewerColumnOption.sortable,
        ds.CampaignTemplateReviewerColumnOption.filterable,
        ds.CampaignTemplateReviewerColumnOption.mandatory,
        ds.CampaignTemplateReviewerColumnOption.hiddenByDefault,
    )
def list_trivial_fields_CampaignTemplateReviewerColumnsOptions(ds: DSLSchema):
    """ List all trivial fields of the CampaignTemplateReviewerColumnsOptions type """
    return (
        ds.CampaignTemplateReviewerColumnsOptions.supported,
    )
def list_trivial_user_fields_CampaignTemplateReviewerColumnsOptions(ds: DSLSchema):
    """ List trivial fields of the CampaignTemplateReviewerColumnsOptions type accessible to USER role """
    return (
        ds.CampaignTemplateReviewerColumnsOptions.supported,
    )
def list_trivial_fields_CampaignTemplateAllowedAnalysisCheck(ds: DSLSchema):
    """ List all trivial fields of the CampaignTemplateAllowedAnalysisCheck type """
    return (
        ds.CampaignTemplateAllowedAnalysisCheck.checkType,
        ds.CampaignTemplateAllowedAnalysisCheck.mandatory,
    )
def list_trivial_user_fields_CampaignTemplateAllowedAnalysisCheck(ds: DSLSchema):
    """ List trivial fields of the CampaignTemplateAllowedAnalysisCheck type accessible to USER role """
    return (
        ds.CampaignTemplateAllowedAnalysisCheck.checkType,
        ds.CampaignTemplateAllowedAnalysisCheck.mandatory,
    )
def list_trivial_fields_CampaignTemplateAiAnalysisOptions(ds: DSLSchema):
    """ List all trivial fields of the CampaignTemplateAiAnalysisOptions type """
    return (
        ds.CampaignTemplateAiAnalysisOptions.supported,
    )
def list_trivial_user_fields_CampaignTemplateAiAnalysisOptions(ds: DSLSchema):
    """ List trivial fields of the CampaignTemplateAiAnalysisOptions type accessible to USER role """
    return (
        ds.CampaignTemplateAiAnalysisOptions.supported,
    )
def list_trivial_fields_CampaignTemplateScheduleSettingsOptions(ds: DSLSchema):
    """ List all trivial fields of the CampaignTemplateScheduleSettingsOptions type """
    return (
        ds.CampaignTemplateScheduleSettingsOptions.supported,
    )
def list_trivial_user_fields_CampaignTemplateScheduleSettingsOptions(ds: DSLSchema):
    """ List trivial fields of the CampaignTemplateScheduleSettingsOptions type accessible to USER role """
    return (
        ds.CampaignTemplateScheduleSettingsOptions.supported,
    )
def list_trivial_fields_CampaignTemplateNotificationSettingsOptions(ds: DSLSchema):
    """ List all trivial fields of the CampaignTemplateNotificationSettingsOptions type """
    return (
        ds.CampaignTemplateNotificationSettingsOptions.supported,
    )
def list_trivial_user_fields_CampaignTemplateNotificationSettingsOptions(ds: DSLSchema):
    """ List trivial fields of the CampaignTemplateNotificationSettingsOptions type accessible to USER role """
    return (
        ds.CampaignTemplateNotificationSettingsOptions.supported,
    )
def list_trivial_fields_CampaignTemplateRevocationSettingsOptions(ds: DSLSchema):
    """ List all trivial fields of the CampaignTemplateRevocationSettingsOptions type """
    return (
        ds.CampaignTemplateRevocationSettingsOptions.supported,
        ds.CampaignTemplateRevocationSettingsOptions.groupMembershipRevocationKnob,
        ds.CampaignTemplateRevocationSettingsOptions.automatedRevocationSupported,
        ds.CampaignTemplateRevocationSettingsOptions.allowedRevocationStatuses,
    )
def list_trivial_user_fields_CampaignTemplateRevocationSettingsOptions(ds: DSLSchema):
    """ List trivial fields of the CampaignTemplateRevocationSettingsOptions type accessible to USER role """
    return (
        ds.CampaignTemplateRevocationSettingsOptions.supported,
        ds.CampaignTemplateRevocationSettingsOptions.groupMembershipRevocationKnob,
        ds.CampaignTemplateRevocationSettingsOptions.automatedRevocationSupported,
        ds.CampaignTemplateRevocationSettingsOptions.allowedRevocationStatuses,
    )

# End of file: andromeda/api/models/config/campaign_template.proto

# File: andromeda/api/models/config/enums.proto
def list_trivial_fields_AccessKeySignificanceMessage(ds: DSLSchema):
    """ List all trivial fields of the AccessKeySignificanceMessage type """
    return (
        ds.AccessKeySignificanceMessage.accessKeySignificance,
    )
def list_trivial_fields_KeyTypeMessage(ds: DSLSchema):
    """ List all trivial fields of the KeyTypeMessage type """
    return (
        ds.KeyTypeMessage.test,
    )
def list_trivial_fields_ConsoleAccessSignificanceMessage(ds: DSLSchema):
    """ List all trivial fields of the ConsoleAccessSignificanceMessage type """
    return (
        ds.ConsoleAccessSignificanceMessage.consoleAccessSignificance,
    )

# End of file: andromeda/api/models/config/enums.proto

# File: andromeda/api/models/campaigns/campaign_instance.proto
def list_trivial_fields_CampaignTransactionStatus(ds: DSLSchema):
    """ List all trivial fields of the CampaignTransactionStatus type """
    return (
        ds.CampaignTransactionStatus.status,
        ds.CampaignTransactionStatus.reason,
        ds.CampaignTransactionStatus.transitionedAt,
        ds.CampaignTransactionStatus.lastStatus,
    )
def list_trivial_user_fields_CampaignTransactionStatus(ds: DSLSchema):
    """ List trivial fields of the CampaignTransactionStatus type accessible to USER role """
    return (
        ds.CampaignTransactionStatus.status,
        ds.CampaignTransactionStatus.reason,
        ds.CampaignTransactionStatus.transitionedAt,
        ds.CampaignTransactionStatus.lastStatus,
    )

# End of file: andromeda/api/models/campaigns/campaign_instance.proto

# File: andromeda/api/models/campaigns/jml_policy_runtime.proto
def list_trivial_fields_ConditionGroupEvaluation(ds: DSLSchema):
    """ List all trivial fields of the ConditionGroupEvaluation type """
    return (
        ds.ConditionGroupEvaluation.results,
    )
def list_trivial_fields_CreateUserMappedUserAttribute(ds: DSLSchema):
    """ List all trivial fields of the CreateUserMappedUserAttribute type """
    return (
        ds.CreateUserMappedUserAttribute.attribute,
        ds.CreateUserMappedUserAttribute.value,
    )
def list_trivial_fields_JmlUserAttribute(ds: DSLSchema):
    """ List all trivial fields of the JmlUserAttribute type """
    return (
        ds.JmlUserAttribute.key,
        ds.JmlUserAttribute.values,
    )
def list_trivial_fields_JmlPlannedChangePreview(ds: DSLSchema):
    """ List all trivial fields of the JmlPlannedChangePreview type """
    return (
        ds.JmlPlannedChangePreview.providerId,
        ds.JmlPlannedChangePreview.scopeId,
        ds.JmlPlannedChangePreview.scopeType,
        ds.JmlPlannedChangePreview.resourceId,
        ds.JmlPlannedChangePreview.resourceName,
        ds.JmlPlannedChangePreview.resourceKind,
    )
def list_trivial_fields_ErrorDetails(ds: DSLSchema):
    """ List all trivial fields of the ErrorDetails type """
    return (
        ds.ErrorDetails.errorCode,
        ds.ErrorDetails.errorMessage,
        ds.ErrorDetails.stackTrace,
        ds.ErrorDetails.timestamp,
    )
def list_trivial_fields_ExecutionStatus(ds: DSLSchema):
    """ List all trivial fields of the ExecutionStatus type """
    return (
        ds.ExecutionStatus.status,
        ds.ExecutionStatus.updatedAt,
        ds.ExecutionStatus.startedAt,
        ds.ExecutionStatus.completedAt,
    )

# End of file: andromeda/api/models/campaigns/jml_policy_runtime.proto

# File: andromeda/api/models/campaigns/campaign_snapshot.proto
def list_trivial_fields_CampaignSnapshotReviewer(ds: DSLSchema):
    """ List all trivial fields of the CampaignSnapshotReviewer type """
    return (
        ds.CampaignSnapshotReviewer.identityId,
        ds.CampaignSnapshotReviewer.name,
        ds.CampaignSnapshotReviewer.email,
        ds.CampaignSnapshotReviewer.state,
        ds.CampaignSnapshotReviewer.type,
        ds.CampaignSnapshotReviewer.username,
    )
def list_trivial_user_fields_CampaignSnapshotReviewer(ds: DSLSchema):
    """ List trivial fields of the CampaignSnapshotReviewer type accessible to USER role """
    return (
        ds.CampaignSnapshotReviewer.identityId,
        ds.CampaignSnapshotReviewer.name,
        ds.CampaignSnapshotReviewer.email,
        ds.CampaignSnapshotReviewer.state,
        ds.CampaignSnapshotReviewer.type,
        ds.CampaignSnapshotReviewer.username,
    )
def list_trivial_fields_CampaignReviewDelegationDetails(ds: DSLSchema):
    """ List all trivial fields of the CampaignReviewDelegationDetails type """
    return (
        ds.CampaignReviewDelegationDetails.originalReviewerIdentityId,
    )
def list_trivial_fields_CampaignSnapshotLevelledReviewerDetails(ds: DSLSchema):
    """ List all trivial fields of the CampaignSnapshotLevelledReviewerDetails type """
    return (
        ds.CampaignSnapshotLevelledReviewerDetails.currentLevel,
        ds.CampaignSnapshotLevelledReviewerDetails.totalLevels,
        ds.CampaignSnapshotLevelledReviewerDetails.index,
    )
def list_trivial_user_fields_CampaignSnapshotLevelledReviewerDetails(ds: DSLSchema):
    """ List trivial fields of the CampaignSnapshotLevelledReviewerDetails type accessible to USER role """
    return (
        ds.CampaignSnapshotLevelledReviewerDetails.currentLevel,
        ds.CampaignSnapshotLevelledReviewerDetails.totalLevels,
    )
def list_trivial_fields_CampaignSnapshotLevelledReviewer(ds: DSLSchema):
    """ List all trivial fields of the CampaignSnapshotLevelledReviewer type """
    return (
        ds.CampaignSnapshotLevelledReviewer.assignedReviewerId,
        ds.CampaignSnapshotLevelledReviewer.assignedReviewerName,
        ds.CampaignSnapshotLevelledReviewer.assignedReviewerEmail,
        ds.CampaignSnapshotLevelledReviewer.originalReviewerId,
        ds.CampaignSnapshotLevelledReviewer.originalReviewerName,
        ds.CampaignSnapshotLevelledReviewer.originalReviewerAssignmentReason,
        ds.CampaignSnapshotLevelledReviewer.level,
    )
def list_trivial_user_fields_CampaignSnapshotLevelledReviewer(ds: DSLSchema):
    """ List trivial fields of the CampaignSnapshotLevelledReviewer type accessible to USER role """
    return (
        ds.CampaignSnapshotLevelledReviewer.assignedReviewerId,
        ds.CampaignSnapshotLevelledReviewer.assignedReviewerName,
        ds.CampaignSnapshotLevelledReviewer.assignedReviewerEmail,
        ds.CampaignSnapshotLevelledReviewer.originalReviewerId,
        ds.CampaignSnapshotLevelledReviewer.originalReviewerName,
        ds.CampaignSnapshotLevelledReviewer.originalReviewerAssignmentReason,
        ds.CampaignSnapshotLevelledReviewer.level,
    )
def list_trivial_fields_CampaignSnapshotReviewReviewerTrail(ds: DSLSchema):
    """ List all trivial fields of the CampaignSnapshotReviewReviewerTrail type """
    return (
        ds.CampaignSnapshotReviewReviewerTrail.action,
        ds.CampaignSnapshotReviewReviewerTrail.reason,
        ds.CampaignSnapshotReviewReviewerTrail.triggeredAt,
        ds.CampaignSnapshotReviewReviewerTrail.triggeredById,
        ds.CampaignSnapshotReviewReviewerTrail.processedAt,
        ds.CampaignSnapshotReviewReviewerTrail.level,
    )
def list_trivial_user_fields_CampaignSnapshotReviewReviewerTrail(ds: DSLSchema):
    """ List trivial fields of the CampaignSnapshotReviewReviewerTrail type accessible to USER role """
    return (
        ds.CampaignSnapshotReviewReviewerTrail.action,
        ds.CampaignSnapshotReviewReviewerTrail.reason,
        ds.CampaignSnapshotReviewReviewerTrail.triggeredAt,
        ds.CampaignSnapshotReviewReviewerTrail.triggeredById,
        ds.CampaignSnapshotReviewReviewerTrail.processedAt,
        ds.CampaignSnapshotReviewReviewerTrail.level,
    )
def list_trivial_fields_EligibilityInfo(ds: DSLSchema):
    """ List all trivial fields of the EligibilityInfo type """
    return (
        ds.EligibilityInfo.eligibilityId,
        ds.EligibilityInfo.eligibilityStatus,
    )
def list_trivial_user_fields_EligibilityInfo(ds: DSLSchema):
    """ List trivial fields of the EligibilityInfo type accessible to USER role """
    return (
        ds.EligibilityInfo.eligibilityId,
        ds.EligibilityInfo.eligibilityStatus,
    )
def list_trivial_fields_UarAgentInstanceData(ds: DSLSchema):
    """ List all trivial fields of the UarAgentInstanceData type """
    return (
        ds.UarAgentInstanceData.id,
        ds.UarAgentInstanceData.name,
        ds.UarAgentInstanceData.externalId,
        ds.UarAgentInstanceData.externalResourceType,
        ds.UarAgentInstanceData.blastRisk,
        ds.UarAgentInstanceData.blastRiskLevel,
        ds.UarAgentInstanceData.providerId,
        ds.UarAgentInstanceData.accountId,
        ds.UarAgentInstanceData.agentId,
    )
def list_trivial_user_fields_UarAgentInstanceData(ds: DSLSchema):
    """ List trivial fields of the UarAgentInstanceData type accessible to USER role """
    return (
        ds.UarAgentInstanceData.id,
        ds.UarAgentInstanceData.name,
        ds.UarAgentInstanceData.externalId,
        ds.UarAgentInstanceData.externalResourceType,
        ds.UarAgentInstanceData.blastRisk,
        ds.UarAgentInstanceData.blastRiskLevel,
        ds.UarAgentInstanceData.providerId,
        ds.UarAgentInstanceData.accountId,
        ds.UarAgentInstanceData.agentId,
    )
def list_trivial_fields_UarAssetData(ds: DSLSchema):
    """ List all trivial fields of the UarAssetData type """
    return (
        ds.UarAssetData.assetId,
        ds.UarAssetData.assetName,
        ds.UarAssetData.assetType,
        ds.UarAssetData.hasOwner,
        ds.UarAssetData.noOwner,
        ds.UarAssetData.suggestedOwner,
        ds.UarAssetData.inventoryDiscovered,
        ds.UarAssetData.andromedaConfigured,
    )
def list_trivial_user_fields_UarAssetData(ds: DSLSchema):
    """ List trivial fields of the UarAssetData type accessible to USER role """
    return (
        ds.UarAssetData.assetId,
        ds.UarAssetData.assetName,
        ds.UarAssetData.assetType,
        ds.UarAssetData.hasOwner,
        ds.UarAssetData.noOwner,
        ds.UarAssetData.suggestedOwner,
        ds.UarAssetData.inventoryDiscovered,
        ds.UarAssetData.andromedaConfigured,
    )
def list_trivial_fields_LastAccessReviewData(ds: DSLSchema):
    """ List all trivial fields of the LastAccessReviewData type """
    return (
        ds.LastAccessReviewData.lastReviewTime,
        ds.LastAccessReviewData.decision,
        ds.LastAccessReviewData.campaignName,
        ds.LastAccessReviewData.reviewerEmail,
        ds.LastAccessReviewData.reason,
        ds.LastAccessReviewData.manager,
        ds.LastAccessReviewData.department,
        ds.LastAccessReviewData.title,
        ds.LastAccessReviewData.aiRecommendation,
    )
def list_trivial_user_fields_LastAccessReviewData(ds: DSLSchema):
    """ List trivial fields of the LastAccessReviewData type accessible to USER role """
    return (
        ds.LastAccessReviewData.lastReviewTime,
        ds.LastAccessReviewData.decision,
        ds.LastAccessReviewData.campaignName,
        ds.LastAccessReviewData.reviewerEmail,
        ds.LastAccessReviewData.reason,
        ds.LastAccessReviewData.manager,
        ds.LastAccessReviewData.department,
        ds.LastAccessReviewData.title,
        ds.LastAccessReviewData.aiRecommendation,
    )
def list_trivial_fields_RevocationStatus(ds: DSLSchema):
    """ List all trivial fields of the RevocationStatus type """
    return (
        ds.RevocationStatus.status,
        ds.RevocationStatus.updatedAt,
        ds.RevocationStatus.reason,
        ds.RevocationStatus.revocationAttempts,
    )
def list_trivial_user_fields_RevocationStatus(ds: DSLSchema):
    """ List trivial fields of the RevocationStatus type accessible to USER role """
    return (
        ds.RevocationStatus.status,
        ds.RevocationStatus.updatedAt,
        ds.RevocationStatus.reason,
        ds.RevocationStatus.revocationAttempts,
    )
def list_trivial_fields_CampaignSnapshotReviewReviewerStatus(ds: DSLSchema):
    """ List all trivial fields of the CampaignSnapshotReviewReviewerStatus type """
    return (
        ds.CampaignSnapshotReviewReviewerStatus.reviewerStatus,
        ds.CampaignSnapshotReviewReviewerStatus.reason,
        ds.CampaignSnapshotReviewReviewerStatus.updatedAt,
        ds.CampaignSnapshotReviewReviewerStatus.updatedById,
        ds.CampaignSnapshotReviewReviewerStatus.updatedByName,
    )
def list_trivial_user_fields_CampaignSnapshotReviewReviewerStatus(ds: DSLSchema):
    """ List trivial fields of the CampaignSnapshotReviewReviewerStatus type accessible to USER role """
    return (
        ds.CampaignSnapshotReviewReviewerStatus.reviewerStatus,
        ds.CampaignSnapshotReviewReviewerStatus.reason,
        ds.CampaignSnapshotReviewReviewerStatus.updatedAt,
        ds.CampaignSnapshotReviewReviewerStatus.updatedById,
        ds.CampaignSnapshotReviewReviewerStatus.updatedByName,
    )
def list_trivial_fields_CampaignSnapshotReviewAction(ds: DSLSchema):
    """ List all trivial fields of the CampaignSnapshotReviewAction type """
    return (
        ds.CampaignSnapshotReviewAction.action,
        ds.CampaignSnapshotReviewAction.reason,
        ds.CampaignSnapshotReviewAction.triggeredAt,
        ds.CampaignSnapshotReviewAction.triggeredById,
        ds.CampaignSnapshotReviewAction.processedAt,
        ds.CampaignSnapshotReviewAction.triggeredByEmail,
        ds.CampaignSnapshotReviewAction.level,
        ds.CampaignSnapshotReviewAction.reviewerSetId,
    )
def list_trivial_user_fields_CampaignSnapshotReviewAction(ds: DSLSchema):
    """ List trivial fields of the CampaignSnapshotReviewAction type accessible to USER role """
    return (
        ds.CampaignSnapshotReviewAction.action,
        ds.CampaignSnapshotReviewAction.reason,
        ds.CampaignSnapshotReviewAction.triggeredAt,
        ds.CampaignSnapshotReviewAction.triggeredById,
        ds.CampaignSnapshotReviewAction.processedAt,
        ds.CampaignSnapshotReviewAction.triggeredByEmail,
        ds.CampaignSnapshotReviewAction.level,
        ds.CampaignSnapshotReviewAction.reviewerSetId,
    )
def list_trivial_fields_ReassignReviewActionData(ds: DSLSchema):
    """ List all trivial fields of the ReassignReviewActionData type """
    return (
        ds.ReassignReviewActionData.reassignedReviewerId,
        ds.ReassignReviewActionData.id,
        ds.ReassignReviewActionData.totalReassignedCount,
    )
def list_trivial_user_fields_ReassignReviewActionData(ds: DSLSchema):
    """ List trivial fields of the ReassignReviewActionData type accessible to USER role """
    return (
        ds.ReassignReviewActionData.reassignedReviewerId,
        ds.ReassignReviewActionData.id,
        ds.ReassignReviewActionData.totalReassignedCount,
    )
def list_trivial_fields_ChangeAssetOwnerActionData(ds: DSLSchema):
    """ List all trivial fields of the ChangeAssetOwnerActionData type """
    return (
        ds.ChangeAssetOwnerActionData.newOwnerIdentityId,
    )
def list_trivial_user_fields_ChangeAssetOwnerActionData(ds: DSLSchema):
    """ List trivial fields of the ChangeAssetOwnerActionData type accessible to USER role """
    return (
        ds.ChangeAssetOwnerActionData.newOwnerIdentityId,
    )
def list_trivial_fields_AccessReviewAiAnalysisCheck(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewAiAnalysisCheck type """
    return (
        ds.AccessReviewAiAnalysisCheck.analysisName,
        ds.AccessReviewAiAnalysisCheck.summary,
        ds.AccessReviewAiAnalysisCheck.status,
        ds.AccessReviewAiAnalysisCheck.category,
        ds.AccessReviewAiAnalysisCheck.checkType,
        ds.AccessReviewAiAnalysisCheck.chosenForRecommendation,
        ds.AccessReviewAiAnalysisCheck.mandatory,
        ds.AccessReviewAiAnalysisCheck.effectOnRecommendation,
    )
def list_trivial_user_fields_AccessReviewAiAnalysisCheck(ds: DSLSchema):
    """ List trivial fields of the AccessReviewAiAnalysisCheck type accessible to USER role """
    return (
        ds.AccessReviewAiAnalysisCheck.analysisName,
        ds.AccessReviewAiAnalysisCheck.summary,
        ds.AccessReviewAiAnalysisCheck.status,
        ds.AccessReviewAiAnalysisCheck.category,
        ds.AccessReviewAiAnalysisCheck.checkType,
        ds.AccessReviewAiAnalysisCheck.chosenForRecommendation,
        ds.AccessReviewAiAnalysisCheck.mandatory,
        ds.AccessReviewAiAnalysisCheck.effectOnRecommendation,
    )
def list_trivial_fields_AccessReviewAiAnalysis(ds: DSLSchema):
    """ List all trivial fields of the AccessReviewAiAnalysis type """
    return (
        ds.AccessReviewAiAnalysis.aiReviewRecommendation,
        ds.AccessReviewAiAnalysis.accessReviewSummary,
    )
def list_trivial_user_fields_AccessReviewAiAnalysis(ds: DSLSchema):
    """ List trivial fields of the AccessReviewAiAnalysis type accessible to USER role """
    return (
        ds.AccessReviewAiAnalysis.aiReviewRecommendation,
        ds.AccessReviewAiAnalysis.accessReviewSummary,
    )

# End of file: andromeda/api/models/campaigns/campaign_snapshot.proto

# File: andromeda/api/models/metrics/campaign_metrics.proto
def list_trivial_fields_CampaignMetrics(ds: DSLSchema):
    """ List all trivial fields of the CampaignMetrics type """
    return (
        ds.CampaignMetrics.completedCampaignsCount,
        ds.CampaignMetrics.ongoingCampaignsCount,
        ds.CampaignMetrics.overdueCampaignsCount,
        ds.CampaignMetrics.roleAssignmentCampaignsCount,
        ds.CampaignMetrics.groupMembershipCampaignsCount,
        ds.CampaignMetrics.providerAssignmentCampaignsCount,
        ds.CampaignMetrics.accountAssignmentCampaignsCount,
        ds.CampaignMetrics.resourceAccessCampaignsCount,
        ds.CampaignMetrics.eligibilityCampaignsCount,
        ds.CampaignMetrics.userAgentAccessCampaignsCount,
        ds.CampaignMetrics.automatedRevocationCount,
        ds.CampaignMetrics.revocationCheckEnabledCount,
        ds.CampaignMetrics.noRevocationCheckCount,
        ds.CampaignMetrics.bucketStartTime,
    )
def list_trivial_user_fields_CampaignMetrics(ds: DSLSchema):
    """ List trivial fields of the CampaignMetrics type accessible to USER role """
    return (
        ds.CampaignMetrics.completedCampaignsCount,
        ds.CampaignMetrics.ongoingCampaignsCount,
        ds.CampaignMetrics.overdueCampaignsCount,
        ds.CampaignMetrics.roleAssignmentCampaignsCount,
        ds.CampaignMetrics.groupMembershipCampaignsCount,
        ds.CampaignMetrics.providerAssignmentCampaignsCount,
        ds.CampaignMetrics.accountAssignmentCampaignsCount,
        ds.CampaignMetrics.resourceAccessCampaignsCount,
        ds.CampaignMetrics.eligibilityCampaignsCount,
        ds.CampaignMetrics.userAgentAccessCampaignsCount,
        ds.CampaignMetrics.automatedRevocationCount,
        ds.CampaignMetrics.revocationCheckEnabledCount,
        ds.CampaignMetrics.noRevocationCheckCount,
        ds.CampaignMetrics.bucketStartTime,
    )
def list_trivial_fields_QuarterlyDataPoint(ds: DSLSchema):
    """ List all trivial fields of the QuarterlyDataPoint type """
    return (
        ds.QuarterlyDataPoint.quarter,
        ds.QuarterlyDataPoint.quarterEndTime,
    )
def list_trivial_user_fields_QuarterlyDataPoint(ds: DSLSchema):
    """ List trivial fields of the QuarterlyDataPoint type accessible to USER role """
    return (
        ds.QuarterlyDataPoint.quarter,
        ds.QuarterlyDataPoint.quarterEndTime,
    )
def list_trivial_fields_CampaignTypeBreakdown(ds: DSLSchema):
    """ List all trivial fields of the CampaignTypeBreakdown type """
    return (
        ds.CampaignTypeBreakdown.roleAssignment,
        ds.CampaignTypeBreakdown.groupMembership,
        ds.CampaignTypeBreakdown.providerAssignment,
        ds.CampaignTypeBreakdown.accountAssignment,
        ds.CampaignTypeBreakdown.resourceAccess,
        ds.CampaignTypeBreakdown.eligibility,
        ds.CampaignTypeBreakdown.userAgentAccess,
    )
def list_trivial_fields_CampaignRevocationBreakdown(ds: DSLSchema):
    """ List all trivial fields of the CampaignRevocationBreakdown type """
    return (
        ds.CampaignRevocationBreakdown.automatedRevocation,
        ds.CampaignRevocationBreakdown.revocationCheckEnabled,
        ds.CampaignRevocationBreakdown.noRevocationCheck,
    )
def list_trivial_fields_CampaignQuarterlyMetrics(ds: DSLSchema):
    """ List all trivial fields of the CampaignQuarterlyMetrics type """
    return (
        ds.CampaignQuarterlyMetrics.tenantId,
        ds.CampaignQuarterlyMetrics.lastComputedAt,
    )
def list_trivial_user_fields_CampaignQuarterlyMetrics(ds: DSLSchema):
    """ List trivial fields of the CampaignQuarterlyMetrics type accessible to USER role """
    return (
        ds.CampaignQuarterlyMetrics.tenantId,
        ds.CampaignQuarterlyMetrics.lastComputedAt,
    )

# End of file: andromeda/api/models/metrics/campaign_metrics.proto

# File: andromeda/utils/graphql.proto
def list_trivial_fields_PageInfo(ds: DSLSchema):
    """ List all trivial fields of the PageInfo type """
    return (
        ds.PageInfo.count,
    )
def list_trivial_user_fields_PageInfo(ds: DSLSchema):
    """ List trivial fields of the PageInfo type accessible to USER role """
    return (
        ds.PageInfo.count,
    )

# End of file: andromeda/utils/graphql.proto

# File: andromeda/utils/common.proto
def list_trivial_fields_Location(ds: DSLSchema):
    """ List all trivial fields of the Location type """
    return (
        ds.Location.city,
        ds.Location.state,
        ds.Location.country,
        ds.Location.latitude,
        ds.Location.longitude,
        ds.Location.accuracyRadius,
    )
def list_trivial_user_fields_Location(ds: DSLSchema):
    """ List trivial fields of the Location type accessible to USER role """
    return (
        ds.Location.city,
        ds.Location.state,
        ds.Location.country,
    )
def list_trivial_fields_GeoLocation(ds: DSLSchema):
    """ List all trivial fields of the GeoLocation type """
    return (
        ds.GeoLocation.city,
        ds.GeoLocation.state,
        ds.GeoLocation.country,
    )
def list_trivial_fields_Tag(ds: DSLSchema):
    """ List all trivial fields of the Tag type """
    return (
        ds.Tag.key,
        ds.Tag.value,
    )
def list_trivial_user_fields_Tag(ds: DSLSchema):
    """ List trivial fields of the Tag type accessible to USER role """
    return (
        ds.Tag.key,
        ds.Tag.value,
    )
def list_trivial_fields_ProvidersPoliciesData(ds: DSLSchema):
    """ List all trivial fields of the ProvidersPoliciesData type """
    return (
        ds.ProvidersPoliciesData.totalPoliciesCount,
    )

# End of file: andromeda/utils/common.proto

# File: andromeda/nonpublic/job_status.proto

# End of file: andromeda/nonpublic/job_status.proto

# File: andromeda/nonpublic/nhi_key_trail.proto

# End of file: andromeda/nonpublic/nhi_key_trail.proto

# File: andromeda/nonpublic/operation_trail.proto

# End of file: andromeda/nonpublic/operation_trail.proto

# File: andromeda/nonpublic/enums.proto

# End of file: andromeda/nonpublic/enums.proto

# File: andromeda/nonpublic/graph/models/graph_enums.proto

# End of file: andromeda/nonpublic/graph/models/graph_enums.proto

# File: andromeda/nonpublic/inventory/inventory_sync.proto

# End of file: andromeda/nonpublic/inventory/inventory_sync.proto

# File: andromeda/nonpublic/conduit/conduit_service.proto

# End of file: andromeda/nonpublic/conduit/conduit_service.proto

# File: andromeda/api/models/config/external_mcp_connection.proto

# End of file: andromeda/api/models/config/external_mcp_connection.proto

# File: andromeda/api/models/config/agent_access_policy.proto

# End of file: andromeda/api/models/config/agent_access_policy.proto

# File: andromeda/api/models/config/access_bundle.proto

# End of file: andromeda/api/models/config/access_bundle.proto

# File: andromeda/api/models/config/webhook_types.proto

# End of file: andromeda/api/models/config/webhook_types.proto

# File: andromeda/api/models/config/enums_derived.proto

# End of file: andromeda/api/models/config/enums_derived.proto

# File: andromeda/api/models/config/worker_registry.proto

# End of file: andromeda/api/models/config/worker_registry.proto

# File: andromeda/api/models/config/inventory_resource_mapping.proto

# End of file: andromeda/api/models/config/inventory_resource_mapping.proto

# File: andromeda/api/models/config/connector_mode.proto

# End of file: andromeda/api/models/config/connector_mode.proto

# File: andromeda/api/models/config/external_license.proto

# End of file: andromeda/api/models/config/external_license.proto

# File: andromeda/api/models/config/andromeda_broker.proto

# End of file: andromeda/api/models/config/andromeda_broker.proto

# File: andromeda/api/models/config/agent_access_policy_bundle.proto

# End of file: andromeda/api/models/config/agent_access_policy_bundle.proto

# File: andromeda/api/models/config/data_rules.proto

# End of file: andromeda/api/models/config/data_rules.proto

# File: andromeda/api/models/config/agent_application_gateway_bypass.proto

# End of file: andromeda/api/models/config/agent_application_gateway_bypass.proto

# File: andromeda/api/models/config/agent_gateway.proto

# End of file: andromeda/api/models/config/agent_gateway.proto

# File: andromeda/api/models/config/ispm_dashboard_widget_config.proto

# End of file: andromeda/api/models/config/ispm_dashboard_widget_config.proto

# File: andromeda/api/models/config/user_data_mapping_profile.proto

# End of file: andromeda/api/models/config/user_data_mapping_profile.proto

# File: andromeda/api/models/config/orchestrator/enums.proto

# End of file: andromeda/api/models/config/orchestrator/enums.proto

# File: andromeda/api/models/recommendation/enum/recommendation_enum.proto

# End of file: andromeda/api/models/recommendation/enum/recommendation_enum.proto

# File: andromeda/utils/options.proto

# End of file: andromeda/utils/options.proto

# File: andromeda/utils/inventory_options.proto

# End of file: andromeda/utils/inventory_options.proto

# File: google/protobuf/struct.proto

# End of file: google/protobuf/struct.proto

# File: google/type/dayofweek.proto

# End of file: google/type/dayofweek.proto
