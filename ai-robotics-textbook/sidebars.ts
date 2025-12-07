import type {SidebarsConfig} from '@docusaurus/plugin-content-docs';

// This runs in Node.js - Don't use client-side code here (browser APIs, JSX...)

/**
 * Creating a sidebar enables you to:
 - create an ordered group of docs
 - render a sidebar for each doc of that group
 - provide next/previous navigation

 The sidebars can be generated from the filesystem, or explicitly defined here.

 Create as many sidebars as you want.
 */
const sidebars: SidebarsConfig = {
  // By default, Docusaurus generates a sidebar from the docs folder structure
  tutorialSidebar: [
    {
      type: 'category',
      label: 'Module 1: ROS 2 Fundamentals',
      items: [
        'module1-ros2/introduction',
        'module1-ros2/concepts',
        'module1-ros2/code-examples',
        'module1-ros2/exercises',
        'module1-ros2/summary',
      ],
    },
    {
      type: 'category',
      label: 'Module 2: Digital Twin & Simulation',
      items: [
        'module2-digital-twin/introduction',
        'module2-digital-twin/concepts',
        'module2-digital-twin/code-examples',
        'module2-digital-twin/exercises',
        'module2-digital-twin/summary',
      ],
    },
    {
      type: 'category',
      label: 'Module 3: AI Robot Brains',
      items: [
        'module3-ai-robot-brain/introduction',
        'module3-ai-robot-brain/concepts',
        'module3-ai-robot-brain/code-examples',
        'module3-ai-robot-brain/exercises',
        'module3-ai-robot-brain/summary',
      ],
    },
    {
      type: 'category',
      label: 'Module 4: Vision-Language Models (VLA)',
      items: [
        'module4-vla/introduction',
        'module4-vla/concepts',
        'module4-vla/code-examples',
        'module4-vla/exercises',
        'module4-vla/summary',
      ],
    },
    {
      type: 'category',
      label: 'Capstone Project',
      items: [
        'capstone-project/introduction',
        'capstone-project/project-definition',
        'capstone-project/implementation',
        'capstone-project/testing',
        'capstone-project/conclusion',
      ],
    },
  ],

  // But you can create a sidebar manually
  /*
  tutorialSidebar: [
    'intro',
    'hello',
    {
      type: 'category',
      label: 'Tutorial',
      items: ['tutorial-basics/create-a-document'],
    },
  ],
   */
};

export default sidebars;
